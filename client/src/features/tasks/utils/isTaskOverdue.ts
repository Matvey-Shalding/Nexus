export function isTaskOverdue(dueDate: string | null | undefined, completed: boolean, groupId?: string): boolean {
	if (completed) {
		return false;
	}

	if (groupId === 'expired') {
		return true;
	}

	if (!dueDate) {
		return false;
	}

	const dateOnlyMatch = /^(\d{4})-(\d{2})-(\d{2})$/.exec(dueDate);
	const parsed = dateOnlyMatch
		? new Date(Number(dateOnlyMatch[1]), Number(dateOnlyMatch[2]) - 1, Number(dateOnlyMatch[3]))
		: new Date(dueDate);

	if (Number.isNaN(parsed.getTime())) {
		return false;
	}

	const today = new Date();
	today.setHours(0, 0, 0, 0);
	parsed.setHours(0, 0, 0, 0);

	return parsed < today;
}
