.PHONY: import test check
import:
	bash install.sh
test:
	python3 -m unittest discover -s tests -v
check:
	@test -f upstream/banco/plantilla/motor_vortice6.s || (echo 'Ejecuta make import'; exit 1)
	@command -v ca65 >/dev/null
	@command -v ld65 >/dev/null
	@cat upstream/COMMIT
