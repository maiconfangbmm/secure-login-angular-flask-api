// src/main.ts (Código Corrigido e Simplificado)

import { bootstrapApplication } from '@angular/platform-browser';
import { provideHttpClient } from '@angular/common/http'; // ⬅️ NOVO: Importe o provedor de HTTP
import { AppComponent } from './app/app'; // Importação da sua classe principal

// Adiciona as configurações de provedores diretamente aqui
bootstrapApplication(AppComponent, {
  providers: [
    provideHttpClient() // ⬅️ ESSENCIAL: Adiciona o provedor de HTTP
  ]
})
  .catch((err) => console.error(err));

  /*
  
  import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
// import { App } from './app/app';
// import { AppComponent } from './app/app.component';
import { AppComponent } from './app/app';

bootstrapApplication(AppComponent, appConfig)
  .catch((err) => console.error(err));

  
  */ 