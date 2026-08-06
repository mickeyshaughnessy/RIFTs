#!/bin/bash
# Deploy RIFTs static game assets to themithrilcompany.com host
set -e
SERVER="root@143.110.131.237"
SSH_KEY="${SSH_KEY:-$HOME/.ssh/id_ed25519}"
DEPLOY_PATH="/var/www/RIFTs"

echo "Deploying RIFTs to $SERVER:$DEPLOY_PATH ..."
ssh -i "$SSH_KEY" "$SERVER" << ENDSSH
set -e
if [ ! -d "$DEPLOY_PATH/.git" ]; then
  mkdir -p /var/www
  git clone https://github.com/mickeyshaughnessy/RIFTs.git "$DEPLOY_PATH"
else
  cd "$DEPLOY_PATH"
  git fetch origin
  git reset --hard origin/main
fi
cd "$DEPLOY_PATH"
echo "RIFTs at \$(git rev-parse --short HEAD)"
ls -la rifts.html
ENDSSH
echo "RIFTs files synced. Ensure TheUSDX is restarted to pick up /rifts.html route."
