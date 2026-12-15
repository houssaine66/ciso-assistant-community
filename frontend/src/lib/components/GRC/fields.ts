export type GRCField = {
	name: string;
	label: string;
	type?: 'text' | 'number' | 'date' | 'datetime-local' | 'checkbox' | 'select';
	required?: boolean;
	options?: { value: string; label: string }[];
};

export const grcFields: Record<string, GRCField[]> = {
	committees: [
		{ name: 'name', label: 'Nom', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'frequency_months', label: 'Périodicité (mois)', type: 'number' }
	],
	'committee-meetings': [
		{ name: 'name', label: 'Nom', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'scheduled_at', label: 'Date et heure', type: 'datetime-local', required: true },
		{ name: 'agenda', label: 'Ordre du jour' },
		{ name: 'minutes', label: 'Procès-verbal' },
		{
			name: 'status',
			label: 'Statut',
			type: 'select',
			options: [
				{ value: 'planned', label: 'Planifiée' },
				{ value: 'held', label: 'Tenue' },
				{ value: 'validated', label: 'Validée' }
			]
		}
	],
	'committee-decisions': [
		{ name: 'name', label: 'Décision', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'due_date', label: 'Échéance', type: 'date' },
		{ name: 'completed', label: 'Terminée', type: 'checkbox' }
	],
	'strategic-axes': [
		{ name: 'name', label: 'Axe stratégique', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'start_date', label: 'Début', type: 'date' },
		{ name: 'end_date', label: 'Fin', type: 'date' }
	],
	'strategic-objectives': [
		{ name: 'name', label: 'Objectif', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'target_date', label: 'Échéance', type: 'date' },
		{ name: 'progress', label: 'Avancement (%)', type: 'number' }
	],
	'hr-events': [
		{ name: 'name', label: 'Événement RH', required: true },
		{ name: 'description', label: 'Description' },
		{
			name: 'event_type',
			label: 'Type',
			type: 'select',
			required: true,
			options: [
				{ value: 'arrival', label: 'Arrivée' },
				{ value: 'mobility', label: 'Mobilité' },
				{ value: 'departure', label: 'Départ' }
			]
		},
		{ name: 'event_date', label: 'Date', type: 'date', required: true },
		{ name: 'access_revoked', label: 'Accès révoqués', type: 'checkbox' },
		{ name: 'equipment_returned', label: 'Matériel restitué', type: 'checkbox' },
		{ name: 'validated', label: 'Validé', type: 'checkbox' }
	],
	'training-plans': [
		{ name: 'name', label: 'Plan de formation', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'year', label: 'Année', type: 'number', required: true },
		{ name: 'budget', label: 'Budget', type: 'number' }
	],
	'training-sessions': [
		{ name: 'name', label: 'Session', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'start_date', label: 'Début', type: 'date', required: true },
		{ name: 'end_date', label: 'Fin', type: 'date' },
		{ name: 'completed', label: 'Terminée', type: 'checkbox' }
	],
	'training-certificates': [
		{ name: 'name', label: 'Attestation', required: true },
		{ name: 'description', label: 'Description' },
		{ name: 'issued_at', label: 'Date de délivrance', type: 'date', required: true },
		{ name: 'expires_at', label: 'Expiration', type: 'date' }
	]
};
