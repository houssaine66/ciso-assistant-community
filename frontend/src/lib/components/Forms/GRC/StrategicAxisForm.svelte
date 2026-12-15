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
		<label for="start_date" class="block font-semibold">start_date</label>
		<input
			id="start_date"
			name="start_date"
			type="date"
			value={values['start_date'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="end_date" class="block font-semibold">end_date</label>
		<input
			id="end_date"
			name="end_date"
			type="date"
			value={values['end_date'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
