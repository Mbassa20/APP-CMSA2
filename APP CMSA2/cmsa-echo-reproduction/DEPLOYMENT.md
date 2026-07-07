# 🚀 Déploiement CMSA Echo sur Netlify

## 📁 Fichiers prêts pour le déploiement

Tous ces fichiers doivent être à la **racine** de votre site Netlify :

```
cmsa-echo-reproduction/
├── index.html                    # Application principale
├── manifest.json                 # Manifeste PWA
├── sw.js                         # Service Worker
├── netlify.toml                  # Configuration Netlify (headers, sécurité)
├── _redirects                    # Redirections Netlify (fallback SPA)
├── favicon.ico                   # Favicon multi-tailles
├── favicon-16.png                # Favicon 16x16
├── favicon-32.png                # Favicon 32x32
├── favicon-48.png                # Favicon 48x48
├── favicon-64.png                # Favicon 64x64
├── favicon-128.png               # Favicon 128x128
├── favicon-192.png               # Favicon 192x192
├── favicon-512.png               # Favicon 512x512
├── apple-touch-icon.png          # Icône iOS
└── logo-centre-medical-saint-ange.png  # Logo (utilisé dans l'app)
```

## 🎯 Méthode 1 : Drag & Drop (la plus simple)

1. Connectez-vous à [app.netlify.com](https://app.netlify.com)
2. Allez dans **Sites**
3. **Glissez-déposez** le dossier `cmsa-echo-reproduction` complet dans la zone "Drag and drop your site output folder here"
4. ⏳ Attendez 30 secondes → votre site est en ligne ! 🎉
5. Vous obtenez une URL type `https://random-name-123.netlify.app`

## 🎯 Méthode 2 : Via Git (recommandé pour les mises à jour)

1. Créez un dépôt Git (GitHub, GitLab, Bitbucket)
2. Poussez le contenu du dossier :
   ```bash
   cd cmsa-echo-reproduction
   git init
   git add .
   git commit -m "Initial commit CMSA Echo PWA"
   git branch -M main
   git remote add origin https://github.com/votre-compte/cmsa-echo.git
   git push -u origin main
   ```
3. Sur Netlify : **Add new site** → **Import an existing project**
4. Sélectionnez votre dépôt
5. **Build settings** :
   - Build command : *(laisser vide)*
   - Publish directory : `.` (ou laisser vide)
6. Cliquez sur **Deploy site**

## 🔧 Configuration PWA sur Netlify

Le fichier `netlify.toml` configure automatiquement :
- ✅ **HTTPS forcé** (Netlify le fournit gratuitement)
- ✅ **Headers de sécurité** (CSP, X-Frame-Options, etc.)
- ✅ **Cache optimal** pour les assets statiques
- ✅ **Headers Service Worker** (`Service-Worker-Allowed: /`)

⚠️ **Important** : Le Service Worker a besoin de `Service-Worker-Allowed: /` pour contrôler tout le scope. C'est déjà configuré dans `netlify.toml`.

## 📱 Vérification PWA après déploiement

Une fois déployé :

1. **Ouvrir Chrome DevTools** (F12) → onglet **Application**
2. Vérifiez :
   - **Manifest** : doit afficher toutes les icônes, nom, thème
   - **Service Workers** : doit montrer `sw.js` actif
   - **Storage** : vérifier que les caches sont créés
3. **Test Lighthouse** (F12 → Lighthouse) :
   - Score PWA attendu : **100/100**
   - Score Performance : ≥ 90
   - Score Accessibility : ≥ 90

## 🎉 Installation de l'app

### Sur PC (Chrome, Edge, Brave)
- Une **icône d'installation (⊕)** apparaît dans la barre d'adresse
- Ou le bouton **"📲 Installer l'app"** dans la toolbar
- L'app s'installe comme une vraie application desktop

### Sur Android
- Menu (⋮) → "Ajouter à l'écran d'accueil" ou "Installer l'application"
- Icône sur l'écran d'accueil, fonctionne **hors-ligne** grâce au Service Worker

### Sur iPhone/iPad (Safari)
- Bouton Partager (carré avec flèche) → "Sur l'écran d'accueil"
- Icône sur l'écran d'accueil, mode PWA

## 🐛 Problèmes courants

### Le Service Worker ne s'enregistre pas
- Vérifiez que vous êtes en **HTTPS** (Netlify le fait auto)
- Vérifiez la console : `Service Worker enregistré` doit s'afficher
- Videz le cache : DevTools → Application → Clear storage

### Le bouton "Installer" n'apparaît pas
- Vérifiez que le manifest est valide : DevTools → Application → Manifest
- Vérifiez qu'il y a au moins une icône **192x192** ET **512x512**
- Le navigateur peut masquer le bouton si l'app est déjà installée

### Les favicons ne s'affichent pas
- Vérifiez que tous les fichiers PNG sont bien uploadés
- Les chemins dans `index.html` sont relatifs (`href="favicon-32.png"`)
- Attendez quelques minutes (propagation CDN Netlify)

## 📊 Domaine personnalisé (optionnel)

Pour utiliser votre propre domaine :
1. **Domain settings** → **Add custom domain**
2. Suivez les instructions pour configurer le DNS
3. HTTPS est automatique et gratuit (Let's Encrypt)
