import { formatGroupTitle } from '../utils/formatGroupTitle';
import { cn } from '@/lib/utils';
import {
	AlertCircle,
	ArrowDown,
	ArrowUp,
	Calendar,
	CalendarDays,
	CalendarRange,
	CheckCircle2,
	Clock,
	Inbox,
	Minus,
	Sun,
} from 'lucide-react';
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
		return <ArrowUp className="text-priority-high-fg size-4 shrink-0" />;
	}
	if (id === 'priority:medium' || title === 'Medium') {
		return <Minus className="text-priority-medium-fg size-4 shrink-0" />;
	}
	if (id === 'priority:low' || title === 'Low') {
		return <ArrowDown className="text-priority-low-fg size-4 shrink-0" />;
	}
	if (id === 'priority:default' || title === 'Default') {
		return <Inbox className="text-text-subtle size-4 shrink-0" />;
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
		<div className={cn('flex items-center gap-2.5', className)}>
			{leading}
			<GroupIcon
				id={id}
				title={title}
			/>
			<span className={cn('text-base font-semibold', isOverdue ? 'text-danger' : 'text-text-primary')}>{label}</span>
			<span className="border-border-subtle bg-surface text-text-muted inline-flex items-center rounded-md border px-2 py-0.5 text-xs font-medium tabular-nums">
				{count}
			</span>
		</div>
	);
};
