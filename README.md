Atividade: Desenvolvimento com Testes Unitários

Cenário escolhido:
Sistema de Reserva de Hotel

Ciclo utilizado:

1. Foi criado inicialmente o teste de reserva válida.
2. Em seguida foi implementado o método reservar_quarto().
3. Foi criado o teste para impedir reservas duplicadas.
4. O método foi ajustado para lançar exceção quando o quarto já estiver ocupado.
5. Foi criado o teste de cancelamento.
6. Foi implementado o método cancelar_reserva().
7. Foram adicionados testes complementares para disponibilidade e tratamento de erros.

Execução dos testes:

Com pytest instalado:

pytest -v

Resultado esperado:

5 testes executados com sucesso.