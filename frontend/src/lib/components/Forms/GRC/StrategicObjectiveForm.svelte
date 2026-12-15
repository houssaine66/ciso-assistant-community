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
		<label for="target_date" class="block font-semibold">target_date</label>
		<input
			id="target_date"
			name="target_date"
			type="date"
			value={values['target_date'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="progress" class="block font-semibold">progress</label>
		<input
			id="progress"
			name="progress"
			type="number"
			value={values['progress'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
