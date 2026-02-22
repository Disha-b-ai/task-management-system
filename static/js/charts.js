async function loadAnalyticsChart() {
    const token = localStorage.getItem("token");

    const res = await fetch("/api/analytics/summary", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    document.getElementById("total").innerText = data.total_tasks;
    document.getElementById("completed").innerText = data.completed_tasks;
    document.getElementById("pending").innerText = data.pending_tasks;
    document.getElementById("overdue").innerText = data.overdue_tasks;

    const ctx = document.getElementById("taskChart").getContext("2d");

    new Chart(ctx, {
        type: "bar",
        data: {
            labels: ["Completed", "Pending", "Overdue"],
            datasets: [{
                label: "Task Status",
                data: [
                    data.completed_tasks,
                    data.pending_tasks,
                    data.overdue_tasks
                ]
            }]
        }
    });
}

loadAnalyticsChart();
