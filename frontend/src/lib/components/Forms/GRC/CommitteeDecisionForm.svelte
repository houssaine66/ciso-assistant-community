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
		<label for="due_date" class="block font-semibold">due_date</label>
		<input
			id="due_date"
			name="due_date"
			type="date"
			value={values['due_date'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="completed" class="block font-semibold">completed</label>
		<input
			id="completed"
			name="completed"
			type="text"
			value={values['completed'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
