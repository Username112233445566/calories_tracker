// Используем данные из window.chartData
document.addEventListener('DOMContentLoaded', function() {
    if (window.chartData) {
        const data = window.chartData;
        
        // График калорий за неделю
        const caloriesCtx = document.getElementById('caloriesChart').getContext('2d');
        const caloriesChart = new Chart(caloriesCtx, {
            type: 'line',
            data: {
                labels: data.dates,
                datasets: [{
                    label: 'Потребленные калории',
                    data: data.calories_consumed,
                    borderColor: 'rgb(75, 192, 192)',
                    tension: 0.1
                }, {
                    label: 'Сожженные калории',
                    data: data.calories_burned,
                    borderColor: 'rgb(255, 99, 132)',
                    tension: 0.1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Динамика калорий за неделю'
                    }
                }
            }
        });

        // График баланса калорий
        const balanceCtx = document.getElementById('balanceChart').getContext('2d');
        const balanceData = [];
        
        // Рассчитываем баланс для каждого дня
        for (let i = 0; i < data.calories_consumed.length; i++) {
            balanceData.push(data.calories_consumed[i] - data.calories_burned[i]);
        }

        const balanceChart = new Chart(balanceCtx, {
            type: 'bar',
            data: {
                labels: data.dates,
                datasets: [{
                    label: 'Баланс калорий',
                    data: balanceData,
                    backgroundColor: balanceData.map(value => 
                        value > 0 ? 'rgba(255, 99, 132, 0.7)' : 'rgba(75, 192, 192, 0.7)'
                    )
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Баланс (потреблено - сожжено)'
                    }
                }
            }
        });

        // Круговой график приемов пищи
        const mealCtx = document.getElementById('mealChart').getContext('2d');
        const mealChart = new Chart(mealCtx, {
            type: 'doughnut',
            data: {
                labels: ['Завтрак', 'Обед', 'Ужин', 'Перекусы'],
                datasets: [{
                    data: [
                        data.meal_distribution.breakfast,
                        data.meal_distribution.lunch,
                        data.meal_distribution.dinner,
                        data.meal_distribution.snack
                    ],
                    backgroundColor: [
                        'rgb(255, 99, 132)',
                        'rgb(54, 162, 235)',
                        'rgb(255, 205, 86)',
                        'rgb(75, 192, 192)'
                    ]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom',
                    },
                    title: {
                        display: true,
                        text: 'Количество приемов пищи по типам'
                    }
                }
            }
        });

        // График активности (тренировки по дням)
        const workoutCtx = document.getElementById('workoutChart').getContext('2d');
        const workoutChart = new Chart(workoutCtx, {
            type: 'bar',
            data: {
                labels: data.dates,
                datasets: [{
                    label: 'Сожжено калорий',
                    data: data.calories_burned,
                    backgroundColor: 'rgba(75, 192, 192, 0.7)'
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Активность по дням'
                    }
                }
            }
        });
    }
});