# 🎮 PlayBase

> Descubra, catalogue e explore o universo dos jogos. A plataforma definitiva para gamers que levam seus games a sério.

**Demo ao vivo:** [playbase-w1kw.vercel.app](https://playbase-w1kw.vercel.app)

---

## 📖 Sobre o Projeto

O **PlayBase** é uma aplicação web de catálogo de jogos desenvolvida com Python e Flask. Os usuários podem explorar jogos em destaque, criar uma conta, fazer login e entrar em contato com a plataforma. O projeto está hospedado na Vercel e utiliza Flask-Mail para envio de e-mails.

---

## 🚀 Funcionalidades

- 🕹️ Catálogo de jogos com destaque para títulos populares
- 👤 Cadastro e autenticação de usuários
- 📬 Página de contato com envio de e-mail via SMTP (Gmail)
- 📱 Interface responsiva e moderna

---

## 🛠️ Tecnologias Utilizadas

| Camada | Tecnologia |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS |
| E-mail | Flask-Mail (SMTP Gmail) |
| Deploy | Vercel (via Procfile) |
| Configuração | python-dotenv |

---

## 📁 Estrutura do Projeto

```
playbase/
├── app.py              # Ponto de entrada da aplicação Flask
├── extensions.py       # Inicialização de extensões (Flask-Mail)
├── Procfile            # Configuração de deploy (Vercel/Heroku)
├── requirements.txt    # Dependências do projeto
├── jogos/              # Blueprint de jogos (rotas e lógica)
├── templates/          # Templates HTML (Jinja2)
└── static/             # Arquivos estáticos (CSS, imagens)
```



<p align="center">Feito com ❤️ por <a href="https://github.com/lucas-canovas">Lucas Canovas</a> e <a href="https://github.com/gabrielspl">Lucas Canovas</a></p>
