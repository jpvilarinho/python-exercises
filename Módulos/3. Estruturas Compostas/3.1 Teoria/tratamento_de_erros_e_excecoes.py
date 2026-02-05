"""
tratamento_de_erros_e_excecoes.py

Este arquivo demonstra erros e exceções comuns em Python e como tratá-las.

Conteúdo abordado:

- O que são exceções (NameError, ValueError, ZeroDivisionError, TypeError, IndexError)
- Como usar try/except
- Como usar else e finally
- Como tratar exceções específicas
- Como capturar a classe da exceção (Exception as e)

Observação:
Alguns exemplos são interativos (pedem input) e estão no menu.
"""

MSG_NUMERADOR = "Numerador: "
MSG_DENOMINADOR = "Denominador: "
MSG_ERRO_GENERICO = "Infelizmente ocorreu um erro!"
MSG_FIM = "Fim do programa!"


def exemplo_name_error() -> None:
    """
    NameError acontece quando você usa uma variável que não existe.

    Em vez de escrever 'print(x)' (que o Pylance reclama),
    usamos exec() para simular esse erro em tempo de execução.
    """
    try:
        exec("print(x)")  # 'x' não existe -> NameError em runtime
    except NameError as e:
        print(f"NameError capturado: {e}")


def exemplo_value_error_input() -> None:
    """ValueError comum: converter texto para int."""
    try:
        n = int(input("Número (tente digitar 'oito'): "))
        print(f"O número digitado foi {n}")
    except ValueError:
        print("ValueError: você não digitou um número inteiro válido.")


def exemplo_zero_division() -> None:
    """ZeroDivisionError: divisão por zero."""
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input("Denominador (tente 0): "))
        r = a / b
        print(f"O resultado é {r}")
    except ZeroDivisionError:
        print("ZeroDivisionError: não é possível dividir por zero.")
    except ValueError:
        print("ValueError: digite números inteiros válidos.")


def exemplo_type_error() -> None:
    """
    Operação com tipos incompatíveis.
    """
    try:
        exec('print(2 / "2")')  # TypeError em runtime
    except TypeError as e:
        print(f"TypeError capturado: {e}")


def exemplo_index_error() -> None:
    """IndexError: acessar índice que não existe."""
    try:
        lst = [3, 6, 4]
        print(lst[3])  # índice inválido (só vai até 2)
    except IndexError as e:
        print(f"IndexError capturado: {e}")


def exemplo_try_except_generico() -> None:
    """
    Exemplo com except genérico (não recomendado na vida real).
    Serve para mostrar a ideia de 'deu ruim, cai aqui'.
    """
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
        print(f"O resultado é {r}")
    except Exception:
        print(MSG_ERRO_GENERICO)


def exemplo_try_except_else() -> None:
    """else roda quando NÃO ocorre exceção."""
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
    except Exception:
        print(MSG_ERRO_GENERICO)
    else:
        print(f"O resultado é {r:.1f}")


def exemplo_try_except_else_finally() -> None:
    """finally roda SEMPRE, com erro ou sem erro."""
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
    except Exception:
        print(MSG_ERRO_GENERICO)
    else:
        print(f"O resultado é {r:.1f}")
    finally:
        print(MSG_FIM)


def exemplo_exception_class() -> None:
    """Captura a classe da exceção (tipo do erro)."""
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
    except Exception as erro:
        print(f"Infelizmente ocorreu o erro {erro.__class__.__name__}!")
    else:
        print(f"O resultado é {r:.1f}")
    finally:
        print(MSG_FIM)


def exemplo_multiplas_excecoes() -> None:
    """Tratamento mais 'profissional': exceções específicas."""
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
    except (ValueError, TypeError):
        print("Erro de tipagem: digite números inteiros válidos.")
    except ZeroDivisionError:
        print("Não é possível dividir um número por zero.")
    except KeyboardInterrupt:
        print("O usuário preferiu não informar os dados.")
    else:
        print(f"O resultado é {r:.1f}")
    finally:
        print(MSG_FIM)


def exemplo_multiplas_excecoes_com_detalhe() -> None:
    """
    Igual ao anterior, mas captura uma exceção genérica no final
    para mostrar detalhes quando algo inesperado ocorrer.
    """
    try:
        a = int(input(MSG_NUMERADOR))
        b = int(input(MSG_DENOMINADOR))
        r = a / b
    except (ValueError, TypeError):
        print("Erro de tipagem: digite números inteiros válidos.")
    except ZeroDivisionError:
        print("Não é possível dividir um número por zero.")
    except KeyboardInterrupt:
        print("O usuário preferiu não informar os dados.")
    except Exception as erro:
        print(f"Erro inesperado: {erro.__class__.__name__} - {erro}")
    else:
        print(f"O resultado é {r:.1f}")
    finally:
        print(MSG_FIM)


def menu() -> str:
    print(
        """
=== TRATAMENTO DE ERROS E EXCEÇÕES ===
[ 1 ] NameError (variável não definida)
[ 2 ] ValueError (input -> int)
[ 3 ] ZeroDivisionError (divisão por zero)
[ 4 ] TypeError (tipos incompatíveis)
[ 5 ] IndexError (índice inválido)

[ 6 ] try/except genérico
[ 7 ] try/except/else
[ 8 ] try/except/else/finally
[ 9 ] Capturar classe da exceção (Exception as e)
[10 ] Múltiplas exceções específicas
[11 ] Múltiplas exceções + erro inesperado detalhado

[ 0 ] Sair
"""
    )
    return input("Escolha uma opção: ").strip()


def main() -> None:
    while True:
        opcao = menu()

        if opcao == "1":
            exemplo_name_error()
        elif opcao == "2":
            exemplo_value_error_input()
        elif opcao == "3":
            exemplo_zero_division()
        elif opcao == "4":
            exemplo_type_error()
        elif opcao == "5":
            exemplo_index_error()
        elif opcao == "6":
            exemplo_try_except_generico()
        elif opcao == "7":
            exemplo_try_except_else()
        elif opcao == "8":
            exemplo_try_except_else_finally()
        elif opcao == "9":
            exemplo_exception_class()
        elif opcao == "10":
            exemplo_multiplas_excecoes()
        elif opcao == "11":
            exemplo_multiplas_excecoes_com_detalhe()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
