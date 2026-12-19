import { cn } from '@/lib/utils';
import { CircleUserRoundIcon } from 'lucide-react';
import React from 'react';

interface Props {
	className?: string;
	iconClassName?: string;
}

export const Avatar: React.FC<Props> = ({ className, iconClassName }) => {
	return (
		<div
			className={cn(
				'border-border-subtle bg-accent-subtle text-accent grid size-8 shrink-0 place-content-center rounded-lg border',
				className,
			)}
		>
			<CircleUserRoundIcon className={cn('size-4', iconClassName)} />
		</div>
	);
};
