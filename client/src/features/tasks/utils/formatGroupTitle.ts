export interface FormattedGroupTitle {
	label: string;
	isOverdue: boolean;
}

export function formatGroupTitle(id: string, title: string): FormattedGroupTitle {
	if (id === 'expired' || title === 'Expired') {
		return { label: 'Overdue', isOverdue: true };
	}

	if (id === 'next_week' || title === 'On next week') {
		return { label: 'Next week', isOverdue: false };
	}

	return { label: title, isOverdue: false };
}
