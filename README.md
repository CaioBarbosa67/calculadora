
# Calculadora

Calculadora desenvolvida em Python com operações matemáticas, testes automatizados e integração contínua usando GitHub Actions.

## Funcionalidades

- Soma
- Subtração
- Multiplicação
- Divisão
- Potência
- Raiz quadrada
- Porcentagem

## Como executar os testes

```bash
python -m unittest discover -s tests -v
```

## Verificação de qualidade

```bash
python -m flake8 src tests --max-line-length=100
```

## Estrutura do projeto

- `src/`: código-fonte da calculadora.
- `tests/`: testes automatizados.
- `.github/workflows/`: configuração da pipeline.
- `.gitignore`: arquivos ignorados pelo Git.

## Pipeline

O projeto utiliza GitHub Actions para automatizar a verificação do código e a execução dos testes.

A pipeline possui etapas de build, teste, package e deploy em staging e produção.

## Versões

- Versão inicial: quatro operações, potência e raiz quadrada.
- Versão 1.0.0: adiciona porcentagem e validação da pipeline com aprovação manual em produção.
- Versão 1.0.1: demonstração de deploy contínuo em produção.

## Autor

Caio
