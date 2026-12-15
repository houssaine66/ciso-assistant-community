<script lang="ts">
	interface Props {
		values?: Record<string, string | number | boolean | null>;
	}
	let { values = {} }: Props = $props();
</script>

<div class="space-y-4">
	<div>
		<label for="name" class="block font-semibold">name</label>
		<input id="name" name="name" type="text" value={values['name'] ?? ''} class="input w-full" />
	</div>
	<div>
		<label for="description" class="block font-semibold">description</label>
		<input
			id="description"
			name="description"
			type="text"
			value={values['description'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="year" class="block font-semibold">year</label>
		<input id="year" name="year" type="number" value={values['year'] ?? ''} class="input w-full" />
	</div>
	<div>
		<label for="budget" class="block font-semibold">budget</label>
		<input
			id="budget"
			name="budget"
			type="number"
			value={values['budget'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
