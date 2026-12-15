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
		<label for="issued_at" class="block font-semibold">issued_at</label>
		<input
			id="issued_at"
			name="issued_at"
			type="date"
			value={values['issued_at'] ?? ''}
			class="input w-full"
		/>
	</div>
	<div>
		<label for="expires_at" class="block font-semibold">expires_at</label>
		<input
			id="expires_at"
			name="expires_at"
			type="date"
			value={values['expires_at'] ?? ''}
			class="input w-full"
		/>
	</div>
</div>
