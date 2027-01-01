declare global {
	const __PREVIEW__: boolean;
	namespace App {}
	interface Window {
		claude?: { hot?: { snapshot: (f: () => unknown) => void; ready: (f: (d: any) => void) => void; data?: any } };
	}
}
export {};
