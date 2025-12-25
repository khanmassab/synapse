
#Local docker
up:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml up -d 
down:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml down 
build: 
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml build 
status:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml ps -a
restart:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml restart
logs:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml logs
logs-f:
	docker compose -f docker-compose.yml -f ./environment/local/docker-compose.local.yml logs -f