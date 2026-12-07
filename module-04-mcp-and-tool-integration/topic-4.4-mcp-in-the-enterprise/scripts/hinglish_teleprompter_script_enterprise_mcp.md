# Hinglish Teleprompter Script: Model Context Protocol (MCP) in the Enterprise

**Module 04**: Model Context Protocol (MCP) & Tool Integration  
**Topic 4.4**: MCP in the Enterprise: Architecture, Remote Transports & Governance  
**Format**: Teleprompter Ready (Spoken Hinglish)  

---

## [CAMERA ON - WELCOME & THE LOCAL VS PRODUCTION REALITY]
"Hey everyone! Welcome back! Aaj hum baat karne wale hain **Topic 4.4: Model Context Protocol (MCP) in the Enterprise** ke baare me.

Dosto, aapne internet par MCP ke tutorials dekhe honge jahan log Claude Desktop ya Cursor me local `stdio` pipe chala kar calculator ya file search tool connect kar dete hain.
Lekin jab aap ek real enterprise client ke samne khade hote hain — jahan 10,000 employees hain, Kubernetes clusters hain, aur SOC2 compliance audits hain — wahan aap local bash processes run nahi kar sakte!
Wahan aapko chahiye:
1. Cloud-native **Remote SSE (Server-Sent Events) over HTTP**.
2. Ek robust **API Gateway** with mTLS and Bearer token auth.
3. Strict **Role-Based Access Control (RBAC)** taaki junior agents financial tools discover hi na kar sakein.
4. Aur high-risk actions ke liye **Human-in-the-Loop Confirmation Gates**!"

---

## [ARCHITECTURE - REMOTE SSE & API GATEWAY]
"Toh architecture kaise kaam karta hai?
Traditional approach me har internal microservice ke liye hum bespoke REST wrappers likhte the. Har endpoint ka custom schema, custom error parsing — complete mess!
Anthropic ka **Model Context Protocol** isse standardize karta hai ek universal **JSON-RPC 2.0 protocol** ke under.

Local dev me hum `stdio` use karte hain, lekin production enterprise me hum use karte hain **Remote SSE Transport**.
MCP servers Docker containers me Kubernetes pods par run hote hain.
Unke aage ek **API Gateway** hota hai — jaise Envoy, Traefik ya Kong.
Jab agent request bhejta hai:
1. Gateway JWT token verify karta hai.
2. Rate limiting check karta hai taaki runaway agent loops backend crash na karein.
3. Aur malicious SQL ya shell injection ko sanitize karta hai!"

---

## [HUMAN-IN-THE-LOOP & GOVERNANCE]
"Aur yahan aati hai enterprise security ki sabse important golden rule:
**Tools do categories me hone chahiye: Safe Read-only tools vs Destructive Write tools.**
Agar ek tool customer search kar raha hai — wo auto-approve hai.
Lekin agar agent bolta hai: *'execute_wire_transfer of $250,000'* — toh system ko execute nahi karna chahiye!
System request ko pause karta hai aur status deta hai: `PENDING_HUMAN_APPROVAL`.
Jab tak ek authorized human manager Slack ya admin dashboard me click karke approve nahi karta, tab tak funds transfer nahi hote!
Aur execution ke baad ek immutable JSON audit log banta hai SOC2 compliance ke liye."

---

## [NOTEBOOK DEMO & OUTRO]
"Chaliye screen par dekhte hain hamara hands-on lab: `day4_enterprise_mcp.ipynb`.
Yahan humne:
1. Ek enterprise MCP tool registry banayi safe vs high-risk tools ke saath.
2. Alice (Sales) aur Carol (CFO) ke role permissions test kiye.
3. Wire transfer tool par human confirmation gate trigger karke dikhaya.
4. Aur complete audit trail generate ki!

Iske saath hamara **Topic 4.4** ready hai.
Agli video me hum cover karenge **Module 05: Systems Integration, n8n aur Browser-Use Agents**!
See you in the next session!"
