<script lang="ts">
	import { onMount } from 'svelte';
	import GRCForm from './GRCForm.svelte';
	import { grcFields } from './fields';

	interface Props {
		slug: string;
		title: string;
	}

	let { slug, title }: Props = $props();

	let records: Record<string, any>[] = $state([]);
	let loading = $state(false);
	let error = $state('');
	let search = $state('');
	let selected: Record<string, any> | null = $state(null);
	let editing = $state(false);
	let formValues: Record<string, any> = $state({});

	const fields = $derived(grcFields[slug] ?? []);
	const endpoint = $derived('/api/grc/' + slug + '/');

	let filtered = $derived(
		records.filter((record) =>
			String(record.name ?? '')
				.toLowerCase()
				.includes(search.toLowerCase())
		)
	);

	async function load() {
		loading = true;
		error = '';

		try {
			const response = await fetch(endpoint, { credentials: 'include' });
			if (!response.ok) throw new Error('API HTTP ' + response.status);
			const data = await response.json();
			records = Array.isArray(data) ? data : (data.results ?? []);
		} catch (e) {
			error = e instanceof Error ? e.message : 'Erreur API';
		} finally {
			loading = false;
		}
	}

	function openCreate() {
		selected = null;
		formValues = {};
		editing = true;
	}

	function openEdit(record: Record<string, any>) {
		selected = record;
		formValues = { ...record };
		editing = true;
	}

	onMount(() => {
		void load();
	});
</script>

<section class="p-6 space-y-5">
	<header class="flex flex-wrap justify-between gap-3 items-center">
		<h1 class="text-2xl font-bold">{title}</h1>
		<button type="button" class="btn preset-filled-primary-500" onclick={openCreate}>
			Nouveau
		</button>
	</header>

	<input
		class="input w-full"
		placeholder="Rechercher..."
		bind:value={search}
		aria-label="Rechercher"
	/>

	{#if error}
		<p class="text-red-500" role="alert">{error}</p>
	{/if}

	{#if loading}
		<p>Chargement...</p>
	{:else if filtered.length === 0}
		<p>Aucun enregistrement.</p>
	{:else}
		<div class="overflow-x-auto">
			<table class="table w-full">
				<thead>
					<tr><th>Nom</th><th>Description</th><th>Action</th></tr>
				</thead>
				<tbody>
					{#each filtered as record (record.id)}
						<tr>
							<td>{record.name ?? '-'}</td>
							<td>{record.description ?? '-'}</td>
							<td>
								<button type="button" class="btn" onclick={() => openEdit(record)}>
									Consulter / modifier
								</button>
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>
	{/if}

	{#if editing}
		<section class="border rounded-xl p-5 space-y-4">
			<h2 class="text-lg font-bold">
				{selected ? 'Modifier' : 'Créer'} : {title}
			</h2>

			<GRCForm {fields} bind:values={formValues} />

			<p class="text-sm text-surface-600-400">
				Enregistrement désactivé jusqu'à validation des permissions et du mécanisme
				d'authentification.
			</p>

			<button type="button" class="btn" onclick={() => (editing = false)}> Fermer </button>
		</section>
	{/if}
</section>
