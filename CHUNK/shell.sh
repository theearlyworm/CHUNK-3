bash create_chunk_directory.sh
mkdir -p CHUNK/backend/src/models
cp backend/src/models/base.py CHUNK/backend/src/models/
cp backend/src/models/post.py CHUNK/backend/src/models/
cp backend/src/models/user.py CHUNK/backend/src/models/
mkdir CHUNK
cp landing_pages/* CHUNK/
cp static/* CHUNK/
mv views.py CHUNK/
mkdir dapps
cp dapps/* dapps/
mkdir database
cp database/* database/
mkdir documentation
cp documentation/* documentation/
mkdir events_and_triggers
cp events_and_triggers/* events_and_triggers/
mkdir -p CHUNK/frontend/src/components
cp frontend/src/components/PostList.vue CHUNK/frontend/src/components/
mkdir -p CHUNK/frontend/src/pages
cp frontend/src/pages/Index.vue CHUNK/frontend/src/pages/
mkdir -p CHUNK/frontend/src/router
cp frontend/src/router/index.js CHUNK/frontend/src/router/
mkdir -p CHUNK/frontend/src/store
cp frontend/src/store/index.js CHUNK/frontend/src/store/
mkdir -p CHUNK/frontend/src/views
cp frontend/src/views/index.vue CHUNK/frontend/src/views/
mkdir -p CHUNK/frontend/src/views/components
cp frontend/src/views/components/PostList.vue CHUNK/frontend/src/views/components/
mkdir -p CHUNK/frontend/src/views/pages
cp frontend/src/views/pages/Index.vue CHUNK/frontend/src/views/pages/
mkdir -p CHUNK/frontend/src/views/router
cp frontend/src/views/router/index.js CHUNK/frontend/src/views/router/
mkdir -p CHUNK/frontend/src/views/store
cp frontend/src/views/store/index.js CHUNK/frontend/src/views/store/
mkdir -p CHUNK/frontend/src/views/components
cp frontend/src/views/components/PostList.vue CHUNK/frontend/src/views/components/
mkdir -p CHUNK/frontend/src/views/pages
cp frontend/src/views/pages/Index.vue CHUNK/frontend/src/views/pages/
mkdir -p CHUNK/frontend/src/views/router
cp frontend/src/views/router/index.js CHUNK/frontend/src/views/router/
mkdir tests
cp tests/* tests/
mkdir -p CHUNK/frontend/src/components/dapps
cp frontend/src/components/dapps/* CHUNK/frontend/src/components/dapps/
create_chunk_directory.sh
