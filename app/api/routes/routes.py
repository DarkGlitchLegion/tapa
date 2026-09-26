from fastapi import APIRouter

from app.api.v1 import appointment, auth, hospital, role, school, shift, user

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(user.router)
api_router.include_router(role.router)
api_router.include_router(school.router)
api_router.include_router(hospital.router)
api_router.include_router(shift.router)
api_router.include_router(appointment.router)
