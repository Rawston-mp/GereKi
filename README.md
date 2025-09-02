# 🍽️ Sistema de Restaurante por Quilo

## 📌 Visão Geral
Este projeto é um **sistema de gestão para Restaurantes por Quilo**, com integração a **balanças**, **leitores de código de barras**, e suporte ao uso de **comandas numeradas de 1 a 100** (cada uma com código de barras).  
O sistema é **instalável** (software local) e voltado para a **gestão de vendas, receitas, despesas e controle financeiro**, de acordo com a legislação brasileira (incluindo lançamentos de **notas fiscais**).

## 🚀 Funcionalidades
- ✅ Cadastro de **clientes, produtos e fornecedores**
- ✅ Gestão de **comandas** (1 a 100, cada uma com código de barras)
- ✅ Integração com **balanças eletrônicas** e **leitores de código de barras**
- ✅ Controle de **vendas** (dinheiro, pix, cartão, fiado)
- ✅ Gestão de **contas correntes** (caixa, pix, cartões, etc.)
- ✅ Registro de **receitas e despesas**
- ✅ Emissão e registro de **notas fiscais** (NFe/NFCe conforme legislação brasileira)
- ✅ Controle de **estoque**
- ✅ Lançamento e acompanhamento de **fiados (contas a receber)**
- ✅ Possibilidade de gerar **orçamentos** (que podem virar vendas)
- ✅ Relatórios gerenciais (fechamento de caixa, vendas, fluxo de caixa, etc.)

## 🏗️ Arquitetura do Sistema
- **Frontend**: React.js (com integração a leitores de código de barras e balanças via API)  
- **Backend**: Node.js (Express ou NestJS)  
- **Banco de Dados**: PostgreSQL  
- **Comunicação com balanças**: via Serial (RS-232/USB) ou TCP  
- **Integração Fiscal**: suporte a XML de NFe/NFCe (importação e exportação)  

## 🗂️ Modelo de Dados
O modelo entidade-relacionamento foi projetado para atender os requisitos principais do restaurante.  

![Modelo de Dados](./docs/diagrama-er.png)

Principais entidades:
- **Cliente**
- **Comanda**
- **Venda e Itens de Venda**
- **Produto**
- **Fornecedor**
- **Nota Fiscal e Itens**
- **Conta Financeira e Movimentos**
- **Receita e Despesa**
- **Orçamento**

👉 O script do banco de dados já está disponível:  
[`/docs/restaurante_kg_schema_postgres.sql`](./docs/restaurante_kg_schema_postgres.sql)

## 🔄 Fluxo de Uso
1. **Cliente recebe uma comanda** (livre → em uso).  
2. **Produtos são pesados ou lidos via código de barras** e adicionados à venda.  
3. **Venda é fechada** com uma ou mais formas de pagamento (dinheiro, pix, cartão, fiado).  
4. **Financeiro é atualizado** automaticamente (movimentação da conta).  
5. Se for **fiado**, gera uma conta a receber.  
6. Se houver **nota fiscal**, gera ou registra o XML correspondente.  
7. **Comanda é encerrada** (em uso → fechada).  

## ⚙️ Requisitos Técnicos
- Node.js (>= 18)  
- PostgreSQL (>= 14)  
- Docker (opcional para ambiente de desenvolvimento)  

## ▶️ Instalação e Uso
Clone o repositório e configure o ambiente:

```bash
# Clone o projeto
git clone https://github.com/seu-usuario/restaurante-kg.git
cd restaurante-kg

# Instale as dependências (backend)
cd backend
npm install

# Configure as variáveis de ambiente
cp .env.example .env

# Rode as migrations no banco
npm run migrate

# Inicie o servidor
npm run dev
