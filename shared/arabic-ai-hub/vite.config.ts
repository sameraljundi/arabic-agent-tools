import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

// PREVIEW=1 builds a single-folder, hash-routed copy that runs from any path
// (used for the private preview). The default build prerenders every page for Vercel.
const preview = process.env.PREVIEW === '1';

// Hash routing ignores page options, and SvelteKit refuses them, so strip them in preview builds.
const stripPageOptions = {
	name: 'strip-page-options',
	enforce: 'pre' as const,
	transform(code: string, id: string) {
		if (!preview || !/src[\\/]routes[\\/].*\+(layout|page)\.ts$/.test(id)) return;
		return code
			.replace(/export const (prerender|ssr|trailingSlash|csr)\s*=[^;]+;/g, '')
			.replace(/export function entries\(\)\s*\{[\s\S]*?\n\}/, '');
	}
};

export default defineConfig({
	define: { __PREVIEW__: JSON.stringify(preview) },
	plugins: [
		stripPageOptions,
		sveltekit({
			compilerOptions: {
				runes: ({ filename }) =>
					filename.split(/[/\\]/).includes('node_modules') ? undefined : true
			},
			adapter: adapter(preview ? { fallback: 'index.html', pages: 'build-preview' } : { pages: 'build' }),
			router: { type: preview ? 'hash' : 'pathname' },
			paths: { relative: true },
			appDir: preview ? 'app' : '_app', // artifact hosting reserves names that start with _
			prerender: { handleHttpError: 'warn' }
		})
	]
});
