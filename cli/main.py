import typer # Typer is a library for building command line (CLI) applications.
from agent.llm import LocalLLM  # Custom class that loads and runs the local LLM (language model).
from engine.stockfish_wrapper import StockfishWrapper # Custom wrapper to interact with Stockfish chess engine.

# Create a CLI app using Typer
app = typer.Typer(help="Power Chess CLI") #"help=" sets the help message when you run `python -m cli.main --help`.

@app.command()
def main(
    model: str = typer.Option(..., "--model", help="Path to GGUF model"),
    engine_path: str = typer.Option(..., "--engine_path", help="Path to Stockfish binary"),
    persona: str = typer.Option("coach", "--persona", help="Persona (coach, napoleon, machiavelli, ceo)")
):
    print("=== Power Chess ===")

    llm = LocalLLM(model)
    stockfish = StockfishWrapper(engine_path)

    while True:
        move = input("Your move (e.g., e4): ").strip()
        if move.lower() in {"quit", "exit"}:
            print("Exiting game. Goodbye!")
            break
        try:
            stockfish.make_move(move)
        except Exception as e:
            print(f"Invalid move: {e}")
            continue

        print(f"You played {move}.")

        from agent.personas import get_persona_prompt

        ...

        # Inside the while True loop
        persona_prompt = get_persona_prompt(persona)
        comment = llm.generate(
            f"Persona={persona}. {persona_prompt} "
            f"Advise on the move '{move}' in one ruthless sentence. Start with 'Law '."
        )
        print(comment)

        reply = stockfish.best_move()
        print(f"Engine replies: {reply}")
        stockfish.make_move(reply)


if __name__ == "__main__":
    app()
