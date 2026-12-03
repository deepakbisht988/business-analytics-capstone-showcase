
document.addEventListener("DOMContentLoaded", function () {

    const dataElement = document.getElementById(
        "analytics-chart-data"
    );

    if (!dataElement || typeof Chart === "undefined") {
        return;
    }

    const charts = JSON.parse(dataElement.textContent);

    const moneyFormatter = new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 0
    });

    const numberFormatter = new Intl.NumberFormat("en-IN");

    const palette = [
        "#2563eb",
        "#16a34a",
        "#f59e0b",
        "#dc2626",
        "#8b5cf6",
        "#0891b2",
        "#64748b",
        "#db2777",
        "#65a30d"
    ];

    charts.forEach(function (chartInfo) {

        const canvas = document.getElementById(chartInfo.id);

        if (!canvas) {
            return;
        }

        const datasets = chartInfo.datasets.map(
            function (dataset, index) {

                const color = palette[index % palette.length];

                return {
                    label: dataset.label,
                    data: dataset.data,

                    borderColor: color,
                    backgroundColor:
                        chartInfo.type === "doughnut"
                            ? palette
                            : color,

                    borderWidth: 2,

                    tension: 0.3,

                    fill: false,

                    borderRadius: chartInfo.type === "bar" ? 5 : 0
                };
            }
        );

        const isDoughnut = chartInfo.type === "doughnut";

        new Chart(canvas, {

            type: chartInfo.type,

            data: {
                labels: chartInfo.labels,
                datasets: datasets
            },

            options: {

                responsive: true,
                maintainAspectRatio: false,

                indexAxis: chartInfo.indexAxis || "x",

                plugins: {

                    legend: {
                        display: isDoughnut || datasets.length > 1,
                        position: "bottom"
                    },

                    tooltip: {
                        callbacks: {

                            label: function (context) {

                                const label =
                                    context.dataset.label || "";

                                const value = context.parsed;

                                let numericValue;

                                if (typeof value === "object" && value !== null) {
                                    numericValue =
                                        chartInfo.indexAxis === "y"
                                            ? value.x
                                            : value.y;
                                } else {
                                    numericValue = value;
                                }

                                if (chartInfo.title.includes("Margin")) {
                                    return label + ": " +
                                        Number(numericValue).toFixed(2) + "%";
                                }

                                if (
                                    chartInfo.title.includes("Sales") ||
                                    chartInfo.title.includes("Profit") ||
                                    chartInfo.title.includes("Payment Amount")
                                ) {
                                    return label + ": " +
                                        moneyFormatter.format(numericValue);
                                }

                                return label + ": " +
                                    numberFormatter.format(numericValue);
                            }
                        }
                    }
                },

                scales: isDoughnut ? {} : {

                    x: {
                        beginAtZero: true
                    },

                    y: {
                        beginAtZero: true
                    }
                }
            }
        });

    });

});
