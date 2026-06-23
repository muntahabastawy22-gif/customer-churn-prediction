# ============================================================
# CREATE HTML WEB INTERFACE FOR YOUR API
# ============================================================

print("\n" + "="*70)
print("🌐 CREATING WEB INTERFACE")
print("="*70)

# Get sample customer data
sample = X_test.iloc[0].to_dict()

html_code = f'''<!DOCTYPE html>
<html>
<head>
    <title>Churn Prediction API</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 10px;
        }}
        .form-group {{
            margin: 15px 0;
        }}
        label {{
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }}
        input {{
            width: 100%;
            padding: 8px;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-sizing: border-box;
        }}
        button {{
            background: #4CAF50;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }}
        button:hover {{
            background: #45a049;
        }}
        #result {{
            margin-top: 20px;
            padding: 15px;
            border-radius: 4px;
            display: none;
        }}
        .success {{
            background: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
        }}
        .error {{
            background: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔮 Customer Churn Prediction API</h1>
        <p>Enter customer information to predict churn probability</p>
        
        <form id="predictionForm">
            <div class="form-group">
                <label>Tenure (months):</label>
                <input type="number" id="tenure" value="{sample.get('tenure', 12)}" required>
            </div>
            
            <div class="form-group">
                <label>Monthly Charges ($):</label>
                <input type="number" step="0.01" id="MonthlyCharges" value="{sample.get('MonthlyCharges', 50)}" required>
            </div>
            
            <div class="form-group">
                <label>Total Charges ($):</label>
                <input type="number" step="0.01" id="TotalCharges" value="{sample.get('TotalCharges', 500)}" required>
            </div>
            
            <button type="submit">🔍 Predict Churn</button>
        </form>
        
        <div id="result"></div>
    </div>
    
    <script>
        const API_URL = 'https://3twh0h7n1g.execute-api.us-east-1.amazonaws.com/prod/predict';
        
        document.getElementById('predictionForm').addEventListener('submit', async (e) => {{
            e.preventDefault();
            
            // Get form data
            const customerData = {json.dumps(sample, indent=12)};
            
            // Update with form values
            customerData.tenure = parseInt(document.getElementById('tenure').value);
            customerData.MonthlyCharges = parseFloat(document.getElementById('MonthlyCharges').value);
            customerData.TotalCharges = parseFloat(document.getElementById('TotalCharges').value);
            
            // Show loading
            const resultDiv = document.getElementById('result');
            resultDiv.style.display = 'block';
            resultDiv.className = '';
            resultDiv.innerHTML = '⏳ Calling API...';
            
            try {{
                const response = await fetch(API_URL, {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json'
                    }},
                    body: JSON.stringify(customerData)
                }});
                
                const result = await response.json();
                
                if (result.success) {{
                    const pred = result.prediction;
                    
                    resultDiv.className = 'success';
                    resultDiv.innerHTML = `
                        <h3>✅ Prediction Result</h3>
                        <p><strong>Will Churn:</strong> ${{pred.will_churn ? 'YES ⚠️' : 'NO ✅'}}</p>
                        <p><strong>Probability:</strong> ${{(pred.prediction * 100).toFixed(1)}}%</p>
                        <p><strong>Confidence:</strong> ${{pred.confidence}}</p>
                    `;
                }} else {{
                    resultDiv.className = 'error';
                    resultDiv.innerHTML = `<h3>❌ Error</h3><p>${{result.error}}</p>`;
                }}
                
            }} catch (error) {{
                resultDiv.className = 'error';
                resultDiv.innerHTML = `<h3>❌ Connection Error</h3><p>${{error.message}}</p>`;
            }}
        }});
    </script>
</body>
</html>'''

# Save HTML file
with open('churn_api_test.html', 'w') as f:
    f.write(html_code)

print(f"\n✅ Created: churn_api_test.html")
print(f"\n📝 How to use:")
print(f"   1. Download churn_api_test.html from your notebook files")
print(f"   2. Open it in any web browser")
print(f"   3. Enter customer data")
print(f"   4. Click 'Predict Churn'")
print(f"   5. See live prediction from your API!")

print(f"\n💡 You can send this HTML file to anyone")
print(f"   They can test your API without any coding!")

print("\n" + "="*70)