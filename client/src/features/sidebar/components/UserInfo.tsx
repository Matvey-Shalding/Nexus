'use client';

import { userOptions } from '../api/queries';
import { cn } from '@/lib/utils';
import { Avatar } from '@/shared/ui/avatar';
import { Skeleton } from '@/shared/ui/skeleton';
import { useQuery } from '@tanstack/react-query';
import React from 'react';

interface Props {
	className?: string;
	avatarClassName?: string;
	showDetails?: boolean;
}

export const UserInfo: React.FC<Props> = ({ className, avatarClassName, showDetails = true }) => {
	const { data: user, isPending } = useQuery({
		...userOptions,
		select: data => data.data,
	});

	return (
		<div className={cn('flex min-w-0 items-center gap-2.5 text-left text-sm', className)}>
			<Avatar className={avatarClassName} />
			{showDetails && (
				<div className="grid min-w-0 flex-1 text-left leading-tight">
					{isPending ? (
						<div className="flex flex-col gap-1">
							<Skeleton className="h-3.5 w-24" />
							<Skeleton className="h-3 w-32" />
						</div>
					) : (
						<>
							<span className="text-text-primary truncate text-sm font-medium">{user?.name}</span>
							<span className="text-text-subtle truncate text-xs">{user?.email}</span>
						</>
					)}
				</div>
			)}
		</div>
	);
};
