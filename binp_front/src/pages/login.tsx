import { Button } from "@/components/base/buttons/button";
import { SocialButton } from "@/components/base/buttons/social-button";
import { Checkbox } from "@/components/base/checkbox/checkbox";
import { Form } from "@/components/base/form/form";
import { Input } from "@/components/base/input/input";
import { UntitledLogoMinimal } from "@/components/foundations/logo/untitledui-logo-minimal";
// Funciones
import { useState, useContext, FormEvent } from "react";
import { AuthContext } from "@/services/auth/auth-context";
import { useNavigate } from "react-router";

export const Login = () => {
    const navigate = useNavigate();
    const { login } = useContext(AuthContext)!;
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');

    const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        const success = await login(username, password);
        console.log(success)
        if (success) {
            navigate('/home');
        } else {
            console.log('Nahhhhhhh ¬_¬')
        }
    }

    return (
        <section className="min-h-screen bg-primary px-4 py-12 sm:bg-secondary md:px-8 md:pt-24">
            <div className="flex w-full flex-col gap-6 bg-primary sm:mx-auto sm:max-w-110 sm:rounded-2xl sm:px-10 sm:py-8 sm:shadow-sm">
                <div className="flex flex-col items-center gap-6 text-center">
                    <UntitledLogoMinimal className="size-12 max-md:hidden" />
                    <UntitledLogoMinimal className="size-10 md:hidden" />
                    <div className="flex flex-col gap-2">
                        <h1 className="text-display-xs font-semibold text-primary">Welcome back</h1>
                        <p className="text-md text-tertiary">Please enter your details.</p>
                    </div>
                </div>

                <Form onSubmit={handleSubmit} className="flex flex-col gap-6">
                    <div className="flex flex-col gap-5">
                        <Input isRequired size="md"
                            type="email"
                            name="email"
                            placeholder="Username"
                            value={username}
                            onChange={setUsername}
                        />
                        <Input isRequired size="md"
                            type="password"
                            name="password"
                            placeholder="Contraseña"
                            value={password}
                            onChange={setPassword}
                        />
                    </div>

                    <div className="flex items-center">
                        <Checkbox label="Remember for 30 days" name="remember" />

                        <Button color="link-color" size="md" href="#" className="ml-auto">
                            Forgot password
                        </Button>
                    </div>

                    <div className="flex flex-col gap-4">
                        <Button type="submit" size="lg">
                            Sign in
                        </Button>
                        <SocialButton social="google" theme="color">
                            Sign in with Google
                        </SocialButton>
                    </div>
                </Form>

                <div className="flex justify-center gap-1 text-center">
                    <span className="text-sm text-tertiary">Don't have an account?</span>
                    <Button color="link-color" size="md" href="#">
                        Sign up
                    </Button>
                </div>
            </div>
        </section>
    );
};
