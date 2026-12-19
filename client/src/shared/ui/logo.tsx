import { LogoIcon } from './logo-icon';
import { cn } from '@/lib/utils';
import React from 'react';

interface Props {
	className?: string;
	showText?: boolean;
}

export const Logo: React.FC<Props> = ({ className, showText = true }) => {
	return (
		<div className={cn('flex items-center gap-2.5 overflow-hidden', className)}>
			<LogoIcon className="size-6 shrink-0" />
			{showText && (
				<span className="font-heading text-text-primary truncate text-base font-semibold tracking-widest uppercase">
					Nexus
				</span>
			)}
		</div>
	);
};
