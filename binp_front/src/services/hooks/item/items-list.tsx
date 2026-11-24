import { ItemInterface, ApiEndpoint } from "./context";

const API = ApiEndpoint

export const getItems = async (): Promise <ItemInterface[]> => {
    const response = await fetch(`${API}/list/`, {
        method: 'GET',
        headers: { 'Content-Type': 'application-json' },
    });

    if (!response.ok) {
        throw new Error(`Error ${response.status}: ${response.statusText}`)
    }

    return response.json()
}