document.addEventListener("DOMContentLoaded", function () {
    Chart.register(ChartDataLabels);

    const dataElement = document.getElementById("monthly-data");

    if (!dataElement) {
        console.error("Monthly data not found");
        return;
    }

    const monthlyData = JSON.parse(dataElement.textContent);

    if (!monthlyData.length) {
        console.warn("No monthly data available");
        return;
    }

    const monthNames = [
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ];

    const labels = monthNames.map(month => `${month}`);

        // -${selectedYear}
    // const labels = monthlyData.map(item => {
    //     const date = new Date(item.payment_month);
    //     return date.toLocaleString('default', { month: 'short', year: 'numeric' });
    // });

    const totals = monthlyData.map(item => item.total);

    const ctx = document.getElementById("monthChart").getContext("2d");

    new Chart(ctx, {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: "Revenue (₵)",
                data: totals,
                backgroundColor: "#0c06b7"
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: true },

                // 🔥 ADD THIS
                datalabels: {
                    anchor: "end",
                    align: "top",
                    color: "#000",
                    font: {
                        weight: "bold",
                        size: 8
                    },
                    formatter: function(value) {
                        return "₵ " + value;
                    }
                }
            },
            scales: {
                x: {
                    title: { display: true, text: "Month" }
                },
                y: {
                    title: { display: false, text: "Revenue (₵)" },
                    ticks: {font:{size:10} },
                    beginAtZero: true
                }
            }
        }
    });

});



// This is for the Pie 

document.addEventListener("DOMContentLoaded", function () {
    Chart.register(ChartDataLabels);

    const propertyData = JSON.parse(
        document.getElementById("propertyTypeData").textContent
    );

    const labels = propertyData.map(item => item.property_type);
    const totals = propertyData.map(item => item.total);

    const totalTenants = totals.reduce((a, b) => a + b, 0);

    const ctx = document.getElementById("propertyTypeChart");

    new Chart(ctx, {
        type: "doughnut",   // modern look
        data: {
            labels: labels,
            datasets: [{
                data: totals,
                backgroundColor: [
                    "#4e73df",
                    "#1cc88a",
                    "#36b9cc",
                    "#f6c23e",
                    "#e74a3b",
                    "#858796"
                ],
                borderColor: "#ffffff",
                borderWidth: 3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: "55%",   
            plugins: {
                legend: {
                    position: "right",
                    labels: {
                        font: {
                            size: 12
                        },
                        padding: 20
                    }
                },
                // 🔥 THIS ADDS FIGURES ON THE DONUT
                datalabels: {
                    color: "#fff",
                    font: {
                        weight: "bold",
                        size: 14
                    },
                    formatter: function(value) {
                        const percentage = ((value / totalTenants) * 100).toFixed(1);
                        return value + "\n" + percentage + "%";
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const value = context.raw;
                            const percentage = ((value / totalTenants) * 100).toFixed(1);
                            return `${value} tenants (${percentage}%)`;
                        }
                    }
                }
            },
            animation: {
                animateScale: true,
                animateRotate: true
            }
        },
        plugins: [{
            id: 'centerText',
            beforeDraw: function(chart) {
                const { width } = chart;
                const { height } = chart;
                const ctx = chart.ctx;
                ctx.restore();
                ctx.font = "bold 20px sans-serif";
                ctx.textBaseline = "middle";
                ctx.textAlign = "right";
                ctx.fillStyle = "#333";
                ctx.fillText(totalTenants + " Tenants", width / 2, height / 2);
                ctx.save();
            }
        }]
    });

});