'use client';

import { cn } from '@/lib/utils';
import { useMergedRefs } from '@/shared/hooks/useMergedRefs';
import { motion } from 'motion/react';
import React, { forwardRef } from 'react';

interface Props {
	taskRef?: React.RefObject<HTMLDivElement | null>;
	children?: React.ReactNode;
	isCompleted?: boolean;
	isDragging?: boolean;
	disableAnimation?: boolean;
	isDropPreview?: boolean;
}

const layoutVariants = {
	initial: { height: 0, opacity: 0 },
	animate: { height: 'auto', opacity: 1 },
	exit: { height: 0, opacity: 0 },
};

const contentVariants = {
	initial: { opacity: 0, y: -6 },
	animate: { opacity: 1, y: 0 },
	exit: { opacity: 0, y: 6 },
};

export const TaskLayout = forwardRef<HTMLDivElement, Props>(
	(
		{ children, taskRef, isCompleted = false, isDragging = false, disableAnimation = false, isDropPreview = false },
		ref,
	) => {
		const mergedRef = useMergedRefs(taskRef, ref);

		const className = cn(
			'group/task border-border-subtle grid min-h-13 w-full grid-cols-12 items-center gap-4 rounded-lg border-b px-3 py-3.5 transition-colors',
			!isCompleted && 'hover:bg-surface-hover',
			isCompleted && 'opacity-50',
			isDragging && 'border-border-strong bg-surface/80 pointer-events-none scale-95 border-dashed opacity-60',
		);

		if (isDropPreview) {
			return (
				<motion.div
					initial={{ height: 0, opacity: 0 }}
					animate={{ height: '56px', opacity: 1 }}
					exit={{ height: 0, opacity: 0 }}
					transition={{ duration: 0.2, ease: 'easeOut' }}
					className="border-accent/40 bg-accent-subtle w-full rounded-lg border-b border-dashed"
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
				variants={layoutVariants}
				initial="initial"
				animate="animate"
				exit="exit"
				transition={{ duration: 0.2, ease: 'easeOut' }}
			>
				<motion.div
					ref={mergedRef}
					variants={contentVariants}
					initial="initial"
					animate="animate"
					exit="exit"
					transition={{ duration: 0.15, ease: 'easeOut' }}
					className={className}
				>
					{children}
				</motion.div>
			</motion.div>
		);
	},
);
