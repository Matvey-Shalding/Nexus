'use client';

import { cn } from '@/lib/utils';
import { useMergedRefs } from '@/shared/hooks/useMergedRefs';
import { motion } from 'motion/react';
import React, { forwardRef } from 'react';

interface Props {
	taskRef?: React.RefObject<HTMLDivElement | null>;
	children?: React.ReactNode;
	isCompleted?: boolean;
	disableAnimation?: boolean;
	isDropPreview?: boolean;
	isDragging?: boolean;
}

export const TaskLayout = forwardRef<HTMLDivElement, Props>(
	({ children, taskRef, isCompleted = false, disableAnimation = false, isDropPreview = false, isDragging }, ref) => {
		const mergedRef = useMergedRefs(taskRef, ref);

		const className = cn(
			'group/task border-border-subtle bg-surface flex w-full flex-col space-y-3 rounded-xl border p-4 transition-colors',
			!isCompleted && 'hover:border-border-strong',
			isCompleted && 'opacity-50',
			isDragging && 'border-border-strong pointer-events-none scale-95 border-dashed opacity-60',
		);

		if (isDropPreview) {
			return (
				<motion.div
					initial={{ height: 0, opacity: 0 }}
					animate={{ height: '104px', opacity: 1 }}
					exit={{ height: 0, opacity: 0 }}
					transition={{ duration: 0.2, ease: 'easeOut' }}
					className="border-accent/40 bg-accent-subtle w-full rounded-xl border border-dashed"
				/>
			);
		}

		if (disableAnimation) {
			return (
				<div
					ref={mergedRef}
					className={className}
				>
					{children}
				</div>
			);
		}

		return (
			<motion.div
				initial={{ height: 0, opacity: 0 }}
				animate={{ height: 'auto', opacity: 1 }}
				exit={{ height: 0, opacity: 0 }}
				transition={{ duration: 0.2, ease: 'easeOut' }}
			>
				<motion.div
					ref={mergedRef}
					initial={{ opacity: 0, y: -6 }}
					animate={{ opacity: 1, y: 0 }}
					exit={{ opacity: 0, y: 6 }}
					transition={{ duration: 0.15, ease: 'easeOut' }}
					className={className}
				>
					{children}
				</motion.div>
			</motion.div>
		);
	},
);

TaskLayout.displayName = 'TaskLayout';
