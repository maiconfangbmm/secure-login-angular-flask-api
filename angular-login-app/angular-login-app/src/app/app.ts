// src/app/app.ts (ou app.component.ts)

import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router'; 
import { Login } from './components/login/login';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    RouterOutlet,
    Login
  ],
  // ⬅️ RECOLOQUE ESTAS LINHAS:
  templateUrl: './app.html', 
  styleUrl: './app.css'
})
export class AppComponent {
  // ...
}