import { createContext, useState, useEffect } from "react";

export const AuthContext = createContext(null);

export const AuthProvider = ({children}) => {
    const [user, setUser] = useState(null);

    useEffect(() => {
        initialize();
    }, []);

    const initialize = async () => {
        const token = localStorage.getItem('token');
        if (token) {
            try {
                const userResponse = await fetch('http://127.0.0.1:8001/auth/users/me/', {
                    method: 'GET',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `JWT ${token}`,
                    }
                });

                if (userResponse.ok) {
                    const userData = await userResponse.json();
                    setUser(userData);
                } else {

                    localStorage.removeItem('token');
                }
            } catch (error) {
                localStorage.removeItem('token');
            }
        }
    }

    const login = async (username, password) => {
        try {
            const response = await fetch('http://127.0.0.1:8001/auth/jwt/create/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({username, password})
            });

            if(!response.ok){
                throw new Error('Login Falied');
            }

            const data = await response.json();
            
            if(data.access){
                localStorage.setItem('token', data.access)

                const userResponse = await fetch('http://127.0.0.1:8001/auth/users/me/', {
                        method: 'GET',
                        headers: {
                            'Content-Type': 'application/json',
                            'Authorization': `JWT ${data.access}`
                        },
                });

                const userData = await userResponse.json();
                setUser(userData);
                return true;
            }
            return false;
        } catch(error) {
            console.error('Login Faied', error);
            return false;
        }
    }

    const logout = async () => {
        try {
            const token = localStorage.getItem('token')
            const response = await fetch('http://127.0.0.1:8001/auth/jwt/verify/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ token })
            });

            if (!response.ok) {
                throw new Error('Logout failed');
            }

            localStorage.removeItem('token')
            setUser(null);
        } catch (error) {
            console.error('"Logout" fallido', error)
        }
    }

    return (
        <AuthContext.Provider value={{user, login, logout}}>
            {children}
        </AuthContext.Provider>
    )
}