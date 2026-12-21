'Graficos para Proyecto Final'
import matplotlib.pyplot as plt
from datos import cargadatos
from analisis import informe_razones, informe_procesadores

def graficar_razones(df):
    resumen = (
        informe_razones(df)
        .reset_index()
        .rename(columns={"Monto_Total": "Monto"})
    )

    grafico = resumen.plot(
        x="Razon",
        y=["Transacciones", "Monto"],
        kind="bar",
        secondary_y="Monto",
        title="Transacciones y Monto por Razón",
        xlabel="Razón",
        ylabel="Transacciones",
        figsize=(10, 6),
        legend=False,
    )
    grafico.right_ax.set_ylabel("Monto ($)")

    handles_izq, _ = grafico.get_legend_handles_labels()
    handles_der, _ = grafico.right_ax.get_legend_handles_labels()
    grafico.legend(
        handles_izq + handles_der,
        ["Transacciones", "Monto"],
        loc="upper right",
    )

    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    return grafico

def graficar_procesadores(df):
    resumen = (
        informe_procesadores(df)
        .reset_index()
        .rename(columns={"Monto_Total": "Monto"})
    )

    grafico = resumen.plot(
        x="Procesador",
        y=["Transacciones", "Monto"],
        kind="bar",
        secondary_y="Monto",
        title="Transacciones y Monto por Procesador",
        xlabel="Procesador",
        ylabel="Transacciones",
        figsize=(10, 6),
        legend=False,
    )
    grafico.right_ax.set_ylabel("Monto ($)")

    handles_izq, _ = grafico.get_legend_handles_labels()
    handles_der, _ = grafico.right_ax.get_legend_handles_labels()
    grafico.legend(
        handles_izq + handles_der,
        ["Transacciones", "Monto"],
        loc="upper right",
    )

    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    return grafico

if __name__ == "__main__":
    df = cargadatos()
    graficar_razones(df)
    graficar_procesadores(df)
    plt.show()