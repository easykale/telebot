

echo "Stopping and removing containers, networks, and volumes..."

# The actual docker command
docker-compose down -v --rmi all
docker system prune -af
echo "Cleanup complete. Project is reset."