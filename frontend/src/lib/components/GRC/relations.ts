export type GRCRelation = {
	endpoint: string;
	required: boolean;
};

export const grcRelations: Record<string, Record<string, GRCRelation>> = {
	committees: {
		chair: { endpoint: 'actors', required: false }
	},
	'committee-meetings': {
		committee: { endpoint: 'committees', required: true }
	},
	'committee-decisions': {
		meeting: { endpoint: 'committee-meetings', required: true },
		responsible: { endpoint: 'actors', required: false }
	},
	'strategic-axes': {},
	'strategic-objectives': {
		axis: { endpoint: 'strategic-axes', required: true }
	},
	'hr-events': {},
	'training-plans': {},
	'training-sessions': {
		plan: { endpoint: 'training-plans', required: true }
	},
	'training-certificates': {
		session: { endpoint: 'training-sessions', required: true },
		holder: { endpoint: 'actors', required: true }
	}
};
