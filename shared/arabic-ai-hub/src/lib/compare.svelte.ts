class Compare {
	ids = $state<string[]>([]);
	load() {
		try {
			const v = JSON.parse(localStorage.getItem('compare') || '[]');
			if (Array.isArray(v)) this.ids = v.filter((x) => typeof x === 'string').slice(0, 4);
		} catch {}
	}
	save() {
		try {
			localStorage.setItem('compare', JSON.stringify(this.ids));
		} catch {}
	}
	has(id: string) {
		return this.ids.includes(id);
	}
	toggle(id: string) {
		if (this.has(id)) this.ids = this.ids.filter((x) => x !== id);
		else this.ids = [...this.ids, id].slice(-4);
		this.save();
	}
}
export const compare = new Compare();
