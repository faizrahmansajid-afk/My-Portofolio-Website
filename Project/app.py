from flask import Flask, render_template, request

app = Flask(__name__)

transactions = [
    {"type":"masuk", "desc":"Gaji", "amount": 5000000},
    {"type":"keluar", "desc":"Jajan", "amount": 100000},
]

@app.route('/finance', methods=['GET','POST'])
def finance():
   error = None
   if request.method == 'POST':
      tipe = request.form.get('type')
      desc = request.form.get('desc', '').strip()
      amount_text = request.form.get('amount', '').strip()
      if not desc:
         error = "Deskripsi harus diisi!"
      elif not amount_text:
         error = "Jumlah harus diisi"
      else:
         amount = int(amount_text)
         if amount <= 0:
            error = "Jumlah harus lebih dari 0"
         else:
            transactions.append({
            "type": tipe,
            "desc": desc,
            "amount": amount
         })
    saldo = sum(
    t['amount'] if t['type'] == 'masuk' else -t['amount']
    for t in transactions
    )
     total_in = sum(
    t['amount']
    for t in transactions
    if t['type'] == 'masuk'
    )
    total_out = sum(
    t['amount']
    for t in transactions
    if t['type'] == 'keluar'
    )
    return render_template(
    'finance.html',
    transaction = transactions,
    saldo = saldo,
    total_in = total_in,
    total_out = total_out,
    error = error 
    )

if __name__ == '__main__':
    app.run(debug=True)