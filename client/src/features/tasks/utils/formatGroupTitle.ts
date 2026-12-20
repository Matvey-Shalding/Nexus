export interface FormattedGroupTitle {
	label: string;
	isOverdue: boolean;
}

export function formatGroupTitle(id: string, title: string): FormattedGroupTitle {
	if (id === 'expired' || title === 'Expired') {
		return { label: 'Overdue', isOverdue: true };
	}

	if (id === 'this_week' || title === 'On this week') {
		return { label: 'This week', isOverdue: false };
	}

	if (id === 'next_week' || title === 'On next week') {
		return { label: 'Next week', isOverdue: false };
	}

	return { label: title, isOverdue: false };
}
