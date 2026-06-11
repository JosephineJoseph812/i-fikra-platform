# =========================================================
# =========================================================
# ---------------------------------------------------------
# APPLICATION LAYER
# ---------------------------------------------------------
# =========================================================
# =========================================================


echo -e "\n${YELLOW}[APPLICATION LAYER]${NC}\n"

APPLICATION="$ROOT_DIR/src/application"

create_dir "$APPLICATION"



# =========================================================
# ---------------------------------------------------------
# IDENTITY MODULE
# ---------------------------------------------------------
# =========================================================

IDENTITY="$APPLICATION/modules/identity"

create_dir "$IDENTITY"

create_dir "$APPLICATION/use-cases"
create_dir "$APPLICATION/dtos"

# Module Shared Components
create_dir "$IDENTITY/use-cases"
create_dir "$IDENTITY/dtos"
create_dir "$IDENTITY/strategies"


# =========================================================
# USER AGGREGATE
# =========================================================

USER="$IDENTITY/aggregates/user"

create_dir "$USER"

create_dir "$USER/entities"
create_dir "$USER/events"

















# =========================================================
# ---------------------------------------------------------
# IDENTITY MODULE USE CASES
# ---------------------------------------------------------
# =========================================================

IDENTITY="$APPLICATION/use-cases/identity"

create_dir "$IDENTITY"

# =========================================================
# AUTHENTICATION USE CASES
# =========================================================

AUTHENTICATION="$IDENTITY/authentication"

create_dir "$AUTHENTICATION"

# Login Commands
create_dir "$AUTHENTICATION/commands/login"
create_file "$AUTHENTICATION/commands/login/LoginWithPasswordCommand.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithPasswordCommandHandler.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithPasswordCommandValidator.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithSocialCommand.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithSocialCommandHandler.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithBiometricCommand.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithBiometricCommandHandler.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithExternalSystemCommand.cs"
create_file "$AUTHENTICATION/commands/login/LoginWithExternalSystemCommandHandler.cs"

# Logout Commands
create_dir "$AUTHENTICATION/commands/logout"
create_file "$AUTHENTICATION/commands/logout/LogoutCommand.cs"
create_file "$AUTHENTICATION/commands/logout/LogoutCommandHandler.cs"
create_file "$AUTHENTICATION/commands/logout/LogoutAllSessionsCommand.cs"
create_file "$AUTHENTICATION/commands/logout/LogoutAllSessionsCommandHandler.cs"

# Token Commands
create_dir "$AUTHENTICATION/commands/token"
create_file "$AUTHENTICATION/commands/token/RefreshTokenCommand.cs"
create_file "$AUTHENTICATION/commands/token/RefreshTokenCommandHandler.cs"
create_file "$AUTHENTICATION/commands/token/RevokeTokenCommand.cs"
create_file "$AUTHENTICATION/commands/token/RevokeTokenCommandHandler.cs"

# MFA Commands
create_dir "$AUTHENTICATION/commands/mfa"
create_file "$AUTHENTICATION/commands/mfa/EnableMfaCommand.cs"
create_file "$AUTHENTICATION/commands/mfa/EnableMfaCommandHandler.cs"
create_file "$AUTHENTICATION/commands/mfa/DisableMfaCommand.cs"
create_file "$AUTHENTICATION/commands/mfa/DisableMfaCommandHandler.cs"
create_file "$AUTHENTICATION/commands/mfa/VerifyMfaCommand.cs"
create_file "$AUTHENTICATION/commands/mfa/VerifyMfaCommandHandler.cs"
create_file "$AUTHENTICATION/commands/mfa/GenerateBackupCodesCommand.cs"
create_file "$AUTHENTICATION/commands/mfa/GenerateBackupCodesCommandHandler.cs"

# Authentication Queries
create_dir "$AUTHENTICATION/queries"
create_file "$AUTHENTICATION/queries/ValidateTokenQuery.cs"
create_file "$AUTHENTICATION/queries/ValidateTokenQueryHandler.cs"
create_file "$AUTHENTICATION/queries/GetAuthenticationMethodsQuery.cs"
create_file "$AUTHENTICATION/queries/GetAuthenticationMethodsQueryHandler.cs"

# =========================================================
# USER MANAGEMENT USE CASES
# =========================================================

USER_MANAGEMENT="$APP_IDENTITY/user-management"

create_dir "$USER_MANAGEMENT"

# Registration Commands
create_dir "$USER_MANAGEMENT/commands/registration"
create_file "$USER_MANAGEMENT/commands/registration/RegisterUserCommand.cs"
create_file "$USER_MANAGEMENT/commands/registration/RegisterUserCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/registration/RegisterUserCommandValidator.cs"
create_file "$USER_MANAGEMENT/commands/registration/BulkRegisterUsersCommand.cs"
create_file "$USER_MANAGEMENT/commands/registration/BulkRegisterUsersCommandHandler.cs"

# Profile Commands
create_dir "$USER_MANAGEMENT/commands/profile"
create_file "$USER_MANAGEMENT/commands/profile/UpdateUserProfileCommand.cs"
create_file "$USER_MANAGEMENT/commands/profile/UpdateUserProfileCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/profile/UpdateUserSettingsCommand.cs"
create_file "$USER_MANAGEMENT/commands/profile/UpdateUserSettingsCommandHandler.cs"

# Password Commands
create_dir "$USER_MANAGEMENT/commands/password"
create_file "$USER_MANAGEMENT/commands/password/ChangePasswordCommand.cs"
create_file "$USER_MANAGEMENT/commands/password/ChangePasswordCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/password/ResetPasswordCommand.cs"
create_file "$USER_MANAGEMENT/commands/password/ResetPasswordCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/password/RequestPasswordResetCommand.cs"
create_file "$USER_MANAGEMENT/commands/password/RequestPasswordResetCommandHandler.cs"

# Status Commands
create_dir "$USER_MANAGEMENT/commands/status"
create_file "$USER_MANAGEMENT/commands/status/ActivateUserCommand.cs"
create_file "$USER_MANAGEMENT/commands/status/ActivateUserCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/status/DeactivateUserCommand.cs"
create_file "$USER_MANAGEMENT/commands/status/DeactivateUserCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/status/LockUserCommand.cs"
create_file "$USER_MANAGEMENT/commands/status/LockUserCommandHandler.cs"
create_file "$USER_MANAGEMENT/commands/status/UnlockUserCommand.cs"
create_file "$USER_MANAGEMENT/commands/status/UnlockUserCommandHandler.cs"

# User Queries
create_dir "$USER_MANAGEMENT/queries"
create_file "$USER_MANAGEMENT/queries/GetUserByIdQuery.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByIdQueryHandler.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByUsernameQuery.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByUsernameQueryHandler.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByEmailQuery.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByEmailQueryHandler.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByPhoneQuery.cs"
create_file "$USER_MANAGEMENT/queries/GetUserByPhoneQueryHandler.cs"
create_file "$USER_MANAGEMENT/queries/SearchUsersQuery.cs"
create_file "$USER_MANAGEMENT/queries/SearchUsersQueryHandler.cs"
create_file "$USER_MANAGEMENT/queries/GetUserProfileQuery.cs"
create_file "$USER_MANAGEMENT/queries/GetUserProfileQueryHandler.cs"

# =========================================================
# VERIFICATION USE CASES
# =========================================================

VERIFICATION_UC="$APP_IDENTITY/verification"

create_dir "$VERIFICATION_UC"

# Verification Commands
create_dir "$VERIFICATION_UC/commands"
create_file "$VERIFICATION_UC/commands/SendEmailVerificationCommand.cs"
create_file "$VERIFICATION_UC/commands/SendEmailVerificationCommandHandler.cs"
create_file "$VERIFICATION_UC/commands/VerifyEmailCommand.cs"
create_file "$VERIFICATION_UC/commands/VerifyEmailCommandHandler.cs"
create_file "$VERIFICATION_UC/commands/SendPhoneVerificationCommand.cs"
create_file "$VERIFICATION_UC/commands/SendPhoneVerificationCommandHandler.cs"
create_file "$VERIFICATION_UC/commands/VerifyPhoneCommand.cs"
create_file "$VERIFICATION_UC/commands/VerifyPhoneCommandHandler.cs"
create_file "$VERIFICATION_UC/commands/SendWhatsAppVerificationCommand.cs"
create_file "$VERIFICATION_UC/commands/SendWhatsAppVerificationCommandHandler.cs"
create_file "$VERIFICATION_UC/commands/VerifyWhatsAppCommand.cs"
create_file "$VERIFICATION_UC/commands/VerifyWhatsAppCommandHandler.cs"

# Verification Queries
create_dir "$VERIFICATION_UC/queries"
create_file "$VERIFICATION_UC/queries/GetVerificationStatusQuery.cs"
create_file "$VERIFICATION_UC/queries/GetVerificationStatusQueryHandler.cs"

# =========================================================
# SESSION USE CASES
# =========================================================

SESSION_UC="$APP_IDENTITY/session"

create_dir "$SESSION_UC"

# Session Commands
create_dir "$SESSION_UC/commands"
create_file "$SESSION_UC/commands/TerminateSessionCommand.cs"
create_file "$SESSION_UC/commands/TerminateSessionCommandHandler.cs"
create_file "$SESSION_UC/commands/TerminateAllSessionsCommand.cs"
create_file "$SESSION_UC/commands/TerminateAllSessionsCommandHandler.cs"

# Session Queries
create_dir "$SESSION_UC/queries"
create_file "$SESSION_UC/queries/GetUserSessionsQuery.cs"
create_file "$SESSION_UC/queries/GetUserSessionsQueryHandler.cs"
create_file "$SESSION_UC/queries/GetActiveSessionsQuery.cs"
create_file "$SESSION_UC/queries/GetActiveSessionsQueryHandler.cs"

# =========================================================
# ---------------------------------------------------------
# APPLICATION SERVICES
# ---------------------------------------------------------
# =========================================================

APP_SERVICES="$APPLICATION/services"

create_dir "$APP_SERVICES"

# Identity Services
create_dir "$APP_SERVICES/identity"
create_file "$APP_SERVICES/identity/AuthenticationOrchestrator.cs"
create_file "$APP_SERVICES/identity/UserRegistrationOrchestrator.cs"
create_file "$APP_SERVICES/identity/PasswordResetOrchestrator.cs"
create_file "$APP_SERVICES/identity/MfaOrchestrator.cs"
create_file "$APP_SERVICES/identity/VerificationOrchestrator.cs"
create_file "$APP_SERVICES/identity/SessionOrchestrator.cs"

# Access Services (already created in previous section)
# create_dir "$APP_SERVICES/access"
# ... (access services from previous section)

# =========================================================
# ---------------------------------------------------------
# DTOS
# ---------------------------------------------------------
# =========================================================

DTOS="$APPLICATION/dtos"

create_dir "$DTOS"

# Identity DTOs
create_dir "$DTOS/identity/users"
create_file "$DTOS/identity/users/UserDto.cs"
create_file "$DTOS/identity/users/CreateUserDto.cs"
create_file "$DTOS/identity/users/UpdateUserDto.cs"
create_file "$DTOS/identity/users/UserProfileDto.cs"
create_file "$DTOS/identity/users/UserSettingsDto.cs"

create_dir "$DTOS/identity/authentication"
create_file "$DTOS/identity/authentication/LoginDto.cs"
create_file "$DTOS/identity/authentication/LoginResultDto.cs"
create_file "$DTOS/identity/authentication/TokenDto.cs"
create_file "$DTOS/identity/authentication/MfaChallengeDto.cs"

create_dir "$DTOS/identity/sessions"
create_file "$DTOS/identity/sessions/SessionDto.cs"
create_file "$DTOS/identity/sessions/DeviceInfoDto.cs"

create_dir "$DTOS/identity/verification"
create_file "$DTOS/identity/verification/VerificationDto.cs"
create_file "$DTOS/identity/verification/VerificationResultDto.cs"

# Access DTOs (already created in previous section)
# ...

# Common DTOs
create_dir "$DTOS/common"
create_file "$DTOS/common/PagedResultDto.cs"
create_file "$DTOS/common/ResultDto.cs"
create_file "$DTOS/common/ErrorDto.cs"
create_file "$DTOS/common/ValidationErrorDto.cs"

# =========================================================
# ---------------------------------------------------------
# MAPPERS
# ---------------------------------------------------------
# =========================================================

MAPPERS="$APPLICATION/mappers"

create_dir "$MAPPERS"

# Identity Mappers
create_dir "$MAPPERS/identity"
create_file "$MAPPERS/identity/UserMapper.cs"
create_file "$MAPPERS/identity/CredentialMapper.cs"
create_file "$MAPPERS/identity/SessionMapper.cs"
create_file "$MAPPERS/identity/VerificationMapper.cs"

# Access Mappers (already created in previous section)
# ...

# =========================================================
# ---------------------------------------------------------
# VALIDATORS
# ---------------------------------------------------------
# =========================================================

VALIDATORS="$APPLICATION/validators"

create_dir "$VALIDATORS"

# Identity Validators
create_dir "$VALIDATORS/identity"
create_file "$VALIDATORS/identity/RegisterUserCommandValidator.cs"
create_file "$VALIDATORS/identity/LoginCommandValidator.cs"
create_file "$VALIDATORS/identity/ChangePasswordCommandValidator.cs"
create_file "$VALIDATORS/identity/UpdateUserProfileCommandValidator.cs"
create_file "$VALIDATORS/identity/VerifyEmailCommandValidator.cs"

# Access Validators (already created in previous section)
# ...

# =========================================================
# ---------------------------------------------------------
# BEHAVIORS
# ---------------------------------------------------------
# =========================================================

BEHAVIORS="$APPLICATION/behaviors"

create_dir "$BEHAVIORS"

create_file "$BEHAVIORS/ValidationBehavior.cs"
create_file "$BEHAVIORS/LoggingBehavior.cs"
create_file "$BEHAVIORS/TransactionBehavior.cs"
create_file "$BEHAVIORS/CachingBehavior.cs"
create_file "$BEHAVIORS/PerformanceBehavior.cs"
create_file "$BEHAVIORS/AuditBehavior.cs"
create_file "$BEHAVIORS/RetryBehavior.cs"
create_file "$BEHAVIORS/CircuitBreakerBehavior.cs"

# =========================================================
# ---------------------------------------------------------
# PORTS (Interfaces for Infrastructure)
# ---------------------------------------------------------
# =========================================================

PORTS="$APPLICATION/ports"

create_dir "$PORTS"

# Authentication Ports
create_dir "$PORTS/authentication"
create_file "$PORTS/authentication/IPasswordHasher.cs"
create_file "$PORTS/authentication/ITokenProvider.cs"
create_file "$PORTS/authentication/IMfaProvider.cs"
create_file "$PORTS/authentication/IBiometricProvider.cs"
create_file "$PORTS/authentication/ISocialAuthProvider.cs"

# Communication Ports
create_dir "$PORTS/communication"
create_file "$PORTS/communication/IEmailService.cs"
create_file "$PORTS/communication/ISmsService.cs"
create_file "$PORTS/communication/IWhatsAppService.cs"
create_file "$PORTS/communication/IPushNotificationService.cs"

# Infrastructure Ports
create_dir "$PORTS/infrastructure"
create_file "$PORTS/infrastructure/ICacheService.cs"
create_file "$PORTS/infrastructure/IEventBus.cs"
create_file "$PORTS/infrastructure/IFileStorage.cs"
create_file "$PORTS/infrastructure/ILogger.cs"
create_file "$PORTS/infrastructure/IMetricsCollector.cs"

# External Ports
create_dir "$PORTS/external"
create_file "$PORTS/external/IExternalIdentityProvider.cs"
create_file "$PORTS/external/IOAuthProvider.cs"
create_file "$PORTS/external/ISamlProvider.cs"
create_file "$PORTS/external/ILdapProvider.cs"

# =========================================================
# ---------------------------------------------------------
# EVENTS
# ---------------------------------------------------------
# =========================================================

APP_EVENTS="$APPLICATION/events"

create_dir "$APP_EVENTS"

# Identity Events
create_dir "$APP_EVENTS/identity"
create_file "$APP_EVENTS/identity/UserRegistrationCompletedEvent.cs"
create_file "$APP_EVENTS/identity/LoginAttemptedEvent.cs"
create_file "$APP_EVENTS/identity/PasswordResetRequestedEvent.cs"
create_file "$APP_EVENTS/identity/AccountLockedEvent.cs"

# Access Events
create_dir "$APP_EVENTS/access"
create_file "$APP_EVENTS/access/AccessGrantedEvent.cs"
create_file "$APP_EVENTS/access/AccessRevokedEvent.cs"
create_file "$APP_EVENTS/access/PermissionChangedEvent.cs"

# =========================================================
# ---------------------------------------------------------
# EXCEPTIONS
# ---------------------------------------------------------
# =========================================================

APP_EXCEPTIONS="$APPLICATION/exceptions"

create_dir "$APP_EXCEPTIONS"

create_file "$APP_EXCEPTIONS/ApplicationException.cs"
create_file "$APP_EXCEPTIONS/ValidationException.cs"
create_file "$APP_EXCEPTIONS/UnauthorizedException.cs"
create_file "$APP_EXCEPTIONS/ForbiddenException.cs"
create_file "$APP_EXCEPTIONS/NotFoundException.cs"
create_file "$APP_EXCEPTIONS/ConflictException.cs"

echo -e "${GREEN}✓${NC} All layers created successfully"
This completes the entire IAM service structure 