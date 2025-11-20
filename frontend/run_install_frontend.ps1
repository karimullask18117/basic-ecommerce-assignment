Set-Location 'C:\Users\anand\Downloads\basic_ecommerce_assignment\frontend'
Set-Location 'C:\Users\anand\Downloads\basic_ecommerce_assignment\frontend'
# Switch to http registry to avoid TLS/SSL issues in some Windows environments
npm config set registry http://registry.npmjs.org/
npm config set strict-ssl false
# Clean previous artifacts
Remove-Item -Recurse -Force node_modules,package-lock.json -ErrorAction SilentlyContinue
# Use legacy OpenSSL provider if Node/OpenSSL mismatch exists
$env:NODE_OPTIONS = "--openssl-legacy-provider"
# Install only production dependencies to avoid devDependency resolution issues
npm install --only=prod --legacy-peer-deps
