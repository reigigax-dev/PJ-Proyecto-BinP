import { type UserInterface, DecoderApiEndpoint as APIDecoder, MainApiEndpoint } from "./context";

const API = MainApiEndpoint

const getUserInfo = async (user: string): Promise<UserInterface> => {
    const response = await fetch(`${API}/${user}/`, {
        method: 'GET',
        headers: { 'Content-Type': 'application/json' },
    });

    if (!response.ok) {
        throw new Error(`Error ${response.status}: ${response.statusText}`)
    }
    const userData = await response.json();
    return userData[0];
}

export const getMyUserInfo = async (token: string | null): Promise<UserInterface> => {
    const response = await fetch(`${APIDecoder}/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ token }),
    });

    if (!response.ok) {
        throw new Error(`Error ${response.status}: ${response.statusText}`)
    }
    
    const payload = await response.json()
    return getUserInfo(payload.decoded_token.user_id)
}