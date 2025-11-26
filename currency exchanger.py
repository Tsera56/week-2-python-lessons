<!DOCTYPE html>
<head>
<title>Currency Converter</title>
<style>
    body {
        font-family: Arial, sans-serif;
        background: #f3f4f6;
        padding: 40px;
    }
    .container {
        background: white;
        width: 400px;
        margin: auto;
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0 3px 12px rgba(0,0,0,0.1);
    }
    h2 {
        text-align: center;
        margin-bottom: 20px;
    }
    select, input {
        width: 100%;
        padding: 12px;
        margin-top: 10px;
        margin-bottom: 15px;
        border-radius: 6px;
        border: 1px solid #ccc;
        font-size: 15px;
    }
    button {
        width: 100%;
        padding: 12px;
        background: #2563eb;
        color: white;
        font-size: 16px;
        border: none;
        border-radius: 6px;
        cursor: pointer;
    }
    button:hover {
        background: #1e40af;
    }
    #result {
        margin-top: 15px;
        text-align: center;
        font-size: 18px;
        font-weight: bold;}
</style>
</head>
<body>

<div class="container">
    <h2>Currency Converter</h2>

    <input type="number" id="amount" placeholder="Enter amount">

    <select id="from">
        <option value="USD">USD - US Dollar</option>
        <option value="ZAR">ZAR - South African Rand</option>
        <option value="EUR">EUR - Euro</option>
        <option value="GBP">GBP - British Pound</option>
        <option value="JPY">JPY - Japanese Yen</option>
    </select>

    <select id="to">
        <option value="ZAR">ZAR - South African Rand</option>
        <option value="USD">USD - US Dollar</option>
        <option value="EUR">EUR - Euro</option>
        <option value="GBP">GBP - British Pound</option>
        <option value="JPY">JPY - Japanese Yen</option>
    </select>

    <button onclick="convert()">Convert</button>

    <div id="result"></div>
</div>

<script>
async function convert() {
    let amount = document.getElementById("amount").value;
    let from = document.getElementById("from").value;
    let to = document.getElementById("to").value;

    if (amount === "" || amount <= 0) {
        document.getElementById("result").innerHTML = "Enter a valid amount!";
        return;
    }

    // Fetch exchange rates
    let url = https://api.exchangerate-api.com/v4/latest/${from};
    
    try {
        let response = await fetch(url);
        let data = await response.json();
        let rate = data.rates[to];

        let converted = amount * rate;
        document.getElementById("result").innerHTML =
            ${amount} ${from} = ${converted.toFixed(2)} ${to};
    } catch (error) {
        document.getElementById("result").innerHTML = "Error fetching exchange rates!";
    }
}
</script>

</body>
</html>