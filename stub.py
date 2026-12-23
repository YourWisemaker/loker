import json,http.server
J=lambda i,t,l,c:{"id":i,"title":t,"company_name":"Acme","absolute_url":f"https://job-boards.greenhouse.io/acme/jobs/{i}","location":{"name":l},"departments":[{"name":"Engineering"}],"updated_at":"2026-12-22T00:00:00Z","content":c}
jobs=[J(1,"Backend Engineer","Korea (Remote)","<p>Build APIs.</p>"),
J(2,"Data Engineer","South Korea (Remote)","<p>Build pipelines.</p>"),
J(3,"Support Engineer","United Kingdom (Remote)","<p>£24,000 - £28,000 per annum</p>"),
J(4,"QA Engineer","United Kingdom (Remote)","<p>£24,000 - £28,000 per year</p>"),
J(5,"Platform Engineer","India (Remote)","<p>Salary: ₹12,00,000 - ₹18,00,000 per annum</p>"),
J(7,"Lab Engineer","United States (Remote)","<p>23 month fixed term</p><p>The salary range is $66,500 to $75,900 per annum.</p>"),
J(6,"Mobile Engineer","India (Remote)","<p>Salary: ₹12,00,000 - ₹18,00,000 per year</p>")]
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        b=json.dumps({"jobs":jobs,"meta":{"total":len(jobs)}}).encode()
        s.send_response(200);s.send_header("content-type","application/json");s.send_header("content-length",str(len(b)));s.end_headers();s.wfile.write(b)
    def log_message(*a):pass
http.server.HTTPServer(("127.0.0.1",8931),H).serve_forever()
