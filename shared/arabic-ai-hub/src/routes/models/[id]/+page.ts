import { error } from '@sveltejs/kit';
import { entries as all, byId } from '#lib/data';

export function entries() {
	return all.map((e) => ({ id: e.id }));
}

export function load({ params }) {
	const e = byId.get(params.id);
	if (!e) error(404, 'Not found');
	return { e };
}
