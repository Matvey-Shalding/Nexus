import { Separator } from '@/shared/ui/separator';
import React from 'react';

interface Props {
	className?: string;
	title: string;
	subtitle: string;
}

export const SettingsTabTitle: React.FC<Props> = ({ title, subtitle }) => {
	return (
		<div className="mb-6">
			<div className="space-y-1">
				<h1 className="font-heading text-text-primary text-2xl font-semibold tracking-tight">{title}</h1>
				<p className="text-text-muted text-sm">{subtitle}</p>
			</div>
			<Separator className="mt-4" />
		</div>
	);
};
