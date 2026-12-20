import { formatGroupTitle } from '../utils/formatGroupTitle';
import { cn } from '@/lib/utils';
import { AlertCircle, Calendar, CalendarDays, CalendarRange, CheckCircle2, Clock, Inbox, Sun } from 'lucide-react';
import React from 'react';

interface GroupIconProps {
	id: string;
	title: string;
}

const GroupIcon: React.FC<GroupIconProps> = ({ id, title }) => {
	if (id === 'expired' || title === 'Expired') {
		return <AlertCircle className="text-danger size-4 shrink-0" />;
	}
	if (id === 'no_date' || title === 'No date') {
		return <Inbox className="text-text-muted size-4 shrink-0" />;
	}
	if (id === 'today' || title === 'Today') {
		return <Sun className="text-warning size-4 shrink-0" />;
	}
	if (id === 'tomorrow' || title === 'Tomorrow') {
		return <Calendar className="text-text-muted size-4 shrink-0" />;
	}
	if (id === 'this_week' || title === 'On this week') {
		return <CalendarDays className="text-text-muted size-4 shrink-0" />;
	}
	if (id === 'next_week' || title === 'On next week') {
		return <CalendarRange className="text-text-muted size-4 shrink-0" />;
	}
	if (id === 'later' || title === 'Later') {
		return <Clock className="text-text-muted size-4 shrink-0" />;
	}
	if (id === 'completed' || title === 'Completed') {
		return <CheckCircle2 className="text-success size-4 shrink-0" />;
	}
	if (id === 'priority:high' || title === 'High') {
		return <span className="bg-priority-high-fg size-2.5 shrink-0 rounded-full" />;
	}
	if (id === 'priority:medium' || title === 'Medium') {
		return <span className="bg-priority-medium-fg size-2.5 shrink-0 rounded-full" />;
	}
	if (id === 'priority:low' || title === 'Low') {
		return <span className="bg-priority-low-fg size-2.5 shrink-0 rounded-full" />;
	}
	if (id === 'priority:default' || title === 'Default') {
		return <span className="bg-text-subtle size-2.5 shrink-0 rounded-full" />;
	}

	return <Calendar className="text-text-muted size-4 shrink-0" />;
};

interface GroupHeaderProps {
	id: string;
	title: string;
	count: number;
	leading?: React.ReactNode;
	className?: string;
}

export const GroupHeader: React.FC<GroupHeaderProps> = ({ id, title, count, leading, className }) => {
	const { label, isOverdue } = formatGroupTitle(id, title);

	return (
		<div className={cn('flex items-center gap-2', className)}>
			{leading}
			<GroupIcon
				id={id}
				title={title}
			/>
			<span className={cn('text-base font-semibold', isOverdue ? 'text-danger' : 'text-text-primary')}>{label}</span>
			<span className="bg-surface/50 text-text-subtle rounded px-1.5 py-0.5 text-xs font-medium tabular-nums">
				{count}
			</span>
		</div>
	);
};
