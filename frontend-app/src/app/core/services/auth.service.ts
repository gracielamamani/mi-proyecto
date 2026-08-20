import { Injectable } from '@angular/core';

@Injectable({
    providedIn: 'root'
})
export class AuthService {

    isAuthenticated(): boolean {
        const token = localStorage.getItem('auth_token');
        return !!token;
    }

    saveToken(token: string): void {
        localStorage.setItem('auth_token', token);
    }

    logout(): void {
        localStorage.removeItem('auth_token');
    }
}