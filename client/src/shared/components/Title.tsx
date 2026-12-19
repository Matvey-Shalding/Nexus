import React from 'react';

interface Props {
	title: string;
	children?: React.ReactNode;
}

export const Title: React.FC<Props> = ({ title, children }) => {
	return (
		<div className="border-border-subtle flex w-full items-center justify-between border-b pb-3">
			<h1 className="font-heading text-text-primary text-2xl font-semibold tracking-tight">{title}</h1>
			{children}
		</div>
	);
};
