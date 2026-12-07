
# Stage 1: Build
FROM node:20.11.0-slim AS build

WORKDIR /app

COPY package*.json ./

RUN npm ci

COPY index.js .

RUN npm prune --omit=dev


# Stage 2: Production
FROM node:20.11.0-slim

ENV NODE_ENV=production

WORKDIR /app

COPY --from=build /app/node_modules ./node_modules

COPY --from=build /app/index.js ./index.js

CMD ["node", "index.js"]

