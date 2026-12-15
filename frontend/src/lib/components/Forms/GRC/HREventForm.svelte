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
		<label for="event_type" class="block font-semibold">event_type</label>
		<input
			id="event_type"
			name="event_type"
			type="text"
			value={values['event_type'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="event_date" class="block font-semibold">event_date</label>
		<input
			id="event_date"
			name="event_date"
			type="date"
			value={values['event_date'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
