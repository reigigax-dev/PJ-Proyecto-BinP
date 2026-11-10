import { useState, useEffect, type PropsWithChildren } from "react";
import { AuthContext, type User } from "./auth-context";

export const AuthProvider = ({ children }: PropsWithChildren) => {
    const [user, setUser] = useState<User | null>(null);
    
    useEffect(() => {
        initialize();
    }, []);

    const initialize = async () => {
        const token = localStorage.getItem('token');
        if (token) {
            try {
                const sessionValidate = await fetch('http://127.0.0.1:8000/api/v1/auth/token/validate/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({token}),
                });

                if (sessionValidate.ok) {
                    console.log(sessionValidate);
                    console.log(localStorage);
                } else {
                    // Auth
                    console.log('La sesion ha expirado');
                    localStorage.removeItem('token');
                    localStorage.removeItem('refresh');
                }
            } catch (error) {
                localStorage.removeItem('token');
                localStorage.removeItem('refresh');
            }
        }
    }

    const login = async (email: string, password: string) => {
        try {
            console.log(email, password)

            const loginToken = await fetch('http://127.0.0.1:8000/api/v1/auth/token/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({email, password})
            });

            if (!loginToken.ok) {
                throw new Error('Login fallido');
            }

            const data = await loginToken.json();

            if (data.access) {
                localStorage.setItem('token', data.access);
                localStorage.setItem('refresh', data.refresh);

                const userResponse = await fetch(`http://127.0.0.1:8000/api/v1/my/user/info/${email}/`, {
                    method: 'GET',
                    headers: {
                        'Content-Type': 'application/json',
                        //'Authorization': `Bearer ${data.access}`,
                    }
                });

                const userData = await userResponse.json();
                setUser(userData);
                return true;
            }
            return false;
        } catch (error) {
            console.error('Login fallido', error);
            return false;
        }
    }

    const logout = async () => {
        console.log(localStorage);
        
        localStorage.removeItem('token');
        localStorage.removeItem('refresh');

        console.log(localStorage);
        return true
    }

    return (
        <AuthContext.Provider value={{user, login, logout}}>
            {children}
        </AuthContext.Provider>
    )
}