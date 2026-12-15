<script lang="ts">
	import type { GRCField } from './fields';

	interface Props {
		fields: GRCField[];
		values: Record<string, any>;
		disabled?: boolean;
	}

	let { fields, values = $bindable({}), disabled = false }: Props = $props();
</script>

<div class="space-y-4">
	{#each fields as field}
		<div>
			<label class="block text-sm font-semibold mb-1" for={'grc-' + field.name}>
				{field.label}
				{#if field.required}<span class="text-red-500">*</span>{/if}
			</label>

			{#if field.type === 'checkbox'}
				<input
					id={'grc-' + field.name}
					type="checkbox"
					checked={Boolean(values[field.name])}
					onchange={(event) => (values[field.name] = event.currentTarget.checked)}
					{disabled}
				/>
			{:else if field.type === 'select'}
				<select
					id={'grc-' + field.name}
					class="select w-full"
					value={values[field.name] ?? ''}
					onchange={(event) => (values[field.name] = event.currentTarget.value)}
					required={field.required}
					{disabled}
				>
					<option value="">Sélectionner</option>
					{#each field.options ?? [] as option}
						<option value={option.value}>{option.label}</option>
					{/each}
				</select>
			{:else}
				<input
					id={'grc-' + field.name}
					class="input w-full"
					type={field.type ?? 'text'}
					value={values[field.name] ?? ''}
					oninput={(event) => {
						const value = event.currentTarget.value;
						values[field.name] =
							field.type === 'number' ? (value === '' ? null : Number(value)) : value;
					}}
					required={field.required}
					{disabled}
				/>
			{/if}
		</div>
	{/each}
</div>
