'use client';

import { useRegisterForm } from '..';
import { useRegister } from '../hooks/useRegister';
import { cn } from '@/lib/utils';
import { ControlledInput } from '@/shared/components/ControlledInput';
import { Routes } from '@/shared/config/routes';
import { Button } from '@/shared/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/shared/ui/card';
import { Field, FieldDescription, FieldError, FieldGroup } from '@/shared/ui/field';
import { InputGroupAddon } from '@/shared/ui/input-group';
import { Logo } from '@/shared/ui/logo';
import { Loader, Lock, Mail, User } from 'lucide-react';
import Link from 'next/link';
import { memo } from 'react';

interface Props {
	className?: string;
}

export const RegisterForm: React.FC<Props> = memo(({ className }: { className?: string }) => {
	const { handleSubmit, control, isSubmitting, isValid, setError, errors } = useRegisterForm();

	const { onSubmit } = useRegister(setError);

	return (
		<div className={cn('flex w-120 flex-col gap-6', className)}>
			<Card className="border-border-subtle bg-surface">
				<div className="flex flex-col gap-3">
					<Logo className="self-center" />
					<CardHeader className="text-center">
						<CardTitle className="text-xl">Build your command center</CardTitle>
						<CardDescription>Everything you need to manage your day, in one place.</CardDescription>
					</CardHeader>
				</div>
				<CardContent>
					<form onSubmit={handleSubmit(onSubmit)}>
						<FieldGroup>
							<ControlledInput
								autoFocus
								fieldName="name"
								control={control}
								label="Name"
								placeholder="John Doe"
								type="text"
							>
								<InputGroupAddon>
									<User className="size-4.5" />
								</InputGroupAddon>
							</ControlledInput>
							<ControlledInput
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
							<Field>
								<Field className="grid grid-cols-2 gap-4">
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
										</>
									</ControlledInput>
									<ControlledInput
										fieldName="confirmPassword"
										control={control}
										label="Confirm Password"
										showVisibilityToggle
										placeholder="•••••••••••••••••••••••"
									>
										<>
											<InputGroupAddon>
												<Lock className="size-4.5" />
											</InputGroupAddon>
										</>
									</ControlledInput>
								</Field>
							</Field>
							<Field>
								<div className="flex flex-col gap-y-1">
									<FieldError errors={[errors.root]} />
									<Button
										suppressHydrationWarning
										disabled={!isValid || isSubmitting}
										size="lg"
										type="submit"
									>
										{isSubmitting ? (
											<span className="flex items-center gap-x-1.5">
												<Loader className="size-4 animate-spin" />
												Loading...
											</span>
										) : (
											<span>Launch workspace</span>
										)}
									</Button>
								</div>
								<FieldDescription className="text-center">
									Already have an account? <Link href={Routes.LOGIN}>Sign in</Link>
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
