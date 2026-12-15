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
		<label for="scheduled_at" class="block font-semibold">scheduled_at</label>
		<input
			id="scheduled_at"
			name="scheduled_at"
			type="text"
			value={values['scheduled_at'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="agenda" class="block font-semibold">agenda</label>
		<input
			id="agenda"
			name="agenda"
			type="text"
			value={values['agenda'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="minutes" class="block font-semibold">minutes</label>
		<input
			id="minutes"
			name="minutes"
			type="text"
			value={values['minutes'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
