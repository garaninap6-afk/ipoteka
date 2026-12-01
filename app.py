from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        try:
            amount = float(request.form.get('amount', 0))
            rate = float(request.form.get('rate', 0))
            years = int(request.form.get('years', 0))
            down_payment = float(request.form.get('down_payment', 0))

            if amount <= 0 or rate <= 0 or years <= 0 or down_payment < 0:
                error = "Пожалуйста, введите положительные числа."
            elif down_payment >= amount:
                error = "Первоначальный взнос не может быть больше или равен сумме кредита."
            else:
                loan_body = amount - down_payment

                monthly_rate = rate / 100 / 12
                months = years * 12

                annuity_coeff = (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
                monthly_payment = loan_body * annuity_coeff

                total_payment = monthly_payment * months
                total_interest = total_payment - loan_body

                result = {
                    'loan_body': round(loan_body, 2),
                    'monthly_payment': round(monthly_payment, 2),
                    'total_payment': round(total_payment, 2),
                    'total_interest': round(total_interest, 2)
                }
        except ValueError:
            error = "Пожалуйста, введите корректные числа."

    return render_template('index.html', result=result, error=error)


if __name__ == '__main__':
    app.run(debug=True)