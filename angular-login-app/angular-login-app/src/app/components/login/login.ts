// src/app/components/login/login.ts

import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms'; 
import { HttpClient } from '@angular/common/http'; 
import { CommonModule } from '@angular/common'; 

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [
    FormsModule,
    CommonModule 
  ], 
  templateUrl: './login.html',
  styleUrl: './login.css'
})
export class Login { 
  username: string = '';
  password: string = '';
  message: string | null = null;
  isSuccess: boolean = false;
  private apiUrl = 'http://localhost:5000/login'; 

  constructor(private http: HttpClient) {}

  onSubmit() {
    this.message = 'Tentando login...';
    this.isSuccess = false;
    
    // Constrói o corpo da requisição para logar
    const payload = {
      username: this.username,
      password: this.password
    };

    // 🚨 LOG 1: Mostra a URL e o corpo da requisição ANTES de enviar
    console.log('[LOG ANGULAR] Enviando POST para:', this.apiUrl);
    console.log('[LOG ANGULAR] Corpo da requisição:', payload);

    this.http.post<any>(this.apiUrl, payload).subscribe({
      next: (response) => {
        // 🚨 LOG 2: Mostra a resposta do servidor (se chegar)
        console.log('[LOG ANGULAR] Resposta do servidor recebida:', response);

        if (response.success) {
          this.message = 'Login Bem-Sucedido! Olá, ' + this.username;
          this.isSuccess = true;
        } else {
          this.message = 'Falha no login. Verifique as credenciais.';
          this.isSuccess = false;
        }
      },
      error: (error) => {
        // 🚨 LOG 3: Mostra o erro detalhado da conexão (Headers, Status, etc.)
        console.error('[LOG ANGULAR] Erro Detalhado da Conexão:', error);
        
        // Mantém a mensagem de erro para o usuário
        this.message = 'Erro de conexão com o servidor. O Flask está rodando?';
        this.isSuccess = false;
      }
    });
  }
}