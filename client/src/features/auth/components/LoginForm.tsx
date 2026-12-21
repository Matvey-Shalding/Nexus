'use client';

import { useLoginForm } from '..';
import { useLogIn } from '../hooks/useLogIn';
import { cn } from '@/lib/utils';
import { ControlledInput } from '@/shared/components/ControlledInput';
import { Routes } from '@/shared/config/routes';
import { Button } from '@/shared/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/shared/ui/card';
import { Field, FieldDescription, FieldError, FieldGroup } from '@/shared/ui/field';
import { InputGroupAddon } from '@/shared/ui/input-group';
import { Logo } from '@/shared/ui/logo';
import { Loader, Lock, Mail } from 'lucide-react';
import Link from 'next/link';
import { memo } from 'react';

interface Props {
	className?: string;
}

export const LoginForm: React.FC<Props> = memo(({ className }: { className?: string }) => {
	const { handleSubmit, control, isSubmitting, isValid, setError, errors } = useLoginForm();

	const { onSubmit } = useLogIn(setError);

	return (
		<div className={cn('flex w-120 flex-col gap-6', className)}>
			<Card className="border-border-subtle bg-surface">
				<div className="flex flex-col gap-2">
					<Logo className="self-center" />
					<CardHeader className="text-center">
						<CardTitle className="text-xl">Welcome back</CardTitle>
						<CardDescription>Log in to access your command center.</CardDescription>
					</CardHeader>
				</div>
				<CardContent>
					<form onSubmit={handleSubmit(onSubmit)}>
						<FieldGroup>
							<ControlledInput
								autoFocus
								fieldName="email"
								control={control}
								label="Email"
								type="email"
								placeholder="m@example.com"
							>
								<InputGroupAddon>
									<Mail className="size-4.5" />
								</InputGroupAddon>
							</ControlledInput>

							<ControlledInput
								fieldName="password"
								control={control}
								label="Password"
								showVisibilityToggle
								placeholder="•••••••••••••••••••••••"
							>
								<>
									<InputGroupAddon>
										<Lock className="size-4.5" />
									</InputGroupAddon>
									<InputGroupAddon align="inline-end"></InputGroupAddon>
								</>
							</ControlledInput>

							<Field>
								<div className="flex flex-col gap-y-1">
									<FieldError errors={[errors.root]} />
									<Button
										disabled={!isValid || isSubmitting}
										size="lg"
										type="submit"
									>
										{isSubmitting ? (
											<span className="flex items-center gap-x-1.5">
												<Loader className="size-4 animate-spin" />
												Logging in...
											</span>
										) : (
											<span>Enter workspace</span>
										)}
									</Button>
								</div>
								<FieldDescription className="text-center">
									Don&apost have an account? <Link href={Routes.REGISTER}>Sign up</Link>
								</FieldDescription>
							</Field>
						</FieldGroup>
					</form>
				</CardContent>
			</Card>
			<FieldDescription className="px-6 text-center">
				By clicking continue, you agree to our <a href="#">Terms of Service</a> and <a href="#">Privacy Policy</a>.
			</FieldDescription>
		</div>
	);
});
