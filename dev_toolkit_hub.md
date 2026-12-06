# ⚡ Zero-API Dev Toolkit & Shell Shortcut Hub
*Instant productivity multipliers for developers. No API keys, no quotas, 100% offline-ready.*

## 🛠️ Top 3 Instant Productivity Snippets

### 1. Ultra-Clean Git Status Alias
Add this to your `~/.bashrc` or `~/.zshrc` for instant status clarity:
```bash
alias ggs='git status -sb'
alias ggl='git log --oneline -n 10 --graph --decorate'
```

### 2. One-Liner Port Killer
Kill whatever process is squatting on port 3000 (or any port):
```bash
kill -9 $(lsof -t -i:3000)
```

### 3. Recursive Directory Cleanup (Node / Python Cache)
Nuke all `node_modules`, `__pycache__`, and `.DS_Store` files instantly:
```bash
find . -name "node_modules" -type d -prune -exec rm -rf '{}' +
find . -name "__pycache__" -type d -prune -exec rm -rf '{}' +
find . -name ".DS_Store" -type f -delete
```

---
## 💖 Support the Challenge Wallet
If these zero-API shortcuts saved you 5 minutes today, drop a micro-tip to the **challenge** wallet on Base L2 / EVM:
- **Address:** `0xYourChallengeWalletAddressHere`
- **Goal:** Climbing from $0.00 to $1.00!
