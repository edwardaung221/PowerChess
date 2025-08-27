import typer
from agent.llm import LocalLLM
from engine.stockfish_wrapper import StockfishWrapper

app = typer.Typer(help="Power Chess CLI")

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
        print(llm.generate("stub prompt"))

        reply = stockfish.best_move()
        print(f"Engine replies: {reply}")
        stockfish.make_move(reply)


if __name__ == "__main__":
    app()
