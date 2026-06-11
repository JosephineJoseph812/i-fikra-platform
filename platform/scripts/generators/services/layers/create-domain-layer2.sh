#!/bin/bash

# =========================================================
# =========================================================
# ---------------------------------------------------------
# DOMAIN LAYER
# ---------------------------------------------------------
# =========================================================
# =========================================================

echo -e "\n${YELLOW}[DOMAIN LAYER]${NC}\n"

DOMAIN="$ROOT_DIR/src/domain"

create_dir "$DOMAIN"
create_dir "$DOMAIN/modules"
create_dir "$DOMAIN/repositories"
create_dir "$DOMAIN/services"

# =========================================================
# ---------------------------------------------------------
# IDENTITY MODULE
# ---------------------------------------------------------
# =========================================================

IDENTITY="$DOMAIN/modules/identity"

create_dir "$IDENTITY"

# Module Shared Components
create_dir "$IDENTITY/aggregates"
create_dir "$IDENTITY/value-objects"
create_dir "$IDENTITY/specifications"
create_dir "$IDENTITY/strategies"


# =========================================================
# USER AGGREGATE
# =========================================================

USER="$IDENTITY/aggregates/user"

create_dir "$USER"

create_dir "$USER/entities"
create_dir "$USER/events"

# Aggregate Root
create_file "$USER/User.cs"

# Child Entities
create_file "$USER/entities/UserProfile.cs"
create_file "$USER/entities/UserSettings.cs"
create_file "$USER/entities/UserStatus.cs"

# Aggregate Events
create_file "$USER/events/UserRegistered.cs"
create_file "$USER/events/UserLocked.cs"
create_file "$USER/events/UserUnlocked.cs"
create_file "$USER/events/UserDeactivated.cs"
create_file "$USER/events/UserReactivated.cs"
create_file "$USER/events/UserProfileUpdated.cs"
create_file "$USER/events/UserSettingsUpdated.cs"
create_file "$USER/events/UserDeleted.cs"
create_file "$USER/events/UserRestored.cs"

# =========================================================
# CREDENTIAL AGGREGATE
# =========================================================

CREDENTIAL="$IDENTITY/aggregates/credential"

create_dir "$CREDENTIAL"

create_dir "$CREDENTIAL/entities"
create_dir "$CREDENTIAL/events"

# Aggregate Root
create_file "$CREDENTIAL/Credential.cs"

# Child Entities
create_file "$CREDENTIAL/entities/PasswordCredential.cs"
create_file "$CREDENTIAL/entities/SocialCredential.cs"
create_file "$CREDENTIAL/entities/BiometricCredential.cs"
create_file "$CREDENTIAL/entities/AuthenticatorCredential.cs"
create_file "$CREDENTIAL/entities/ExternalSystemCredential.cs"

# Events
create_file "$CREDENTIAL/events/UserAuthenticated.cs"
create_file "$CREDENTIAL/events/UserPasswordChanged.cs"
create_file "$CREDENTIAL/events/UserPasswordResetRequested.cs"
create_file "$CREDENTIAL/events/UserPasswordResetCompleted.cs"
create_file "$CREDENTIAL/events/UserCredentialAdded.cs"
create_file "$CREDENTIAL/events/UserCredentialRemoved.cs"
create_file "$CREDENTIAL/events/MfaEnabled.cs"
create_file "$CREDENTIAL/events/MfaDisabled.cs"
create_file "$CREDENTIAL/events/MfaChallenged.cs"

# =========================================================
# SESSION AGGREGATE
# =========================================================

SESSION="$IDENTITY/aggregates/session"

create_dir "$SESSION"

create_dir "$SESSION/entities"
create_dir "$SESSION/events"

# Aggregate Root
create_file "$SESSION/Session.cs"

# Child Entities
create_file "$SESSION/entities/DeviceInfo.cs"

# Events
create_file "$SESSION/events/UserSessionStarted.cs"
create_file "$SESSION/events/UserSessionTerminated.cs"

# =========================================================
# VERIFICATION AGGREGATE
# =========================================================

VERIFICATION="$IDENTITY/aggregates/verification"

create_dir "$VERIFICATION"

create_dir "$VERIFICATION/entities"
create_dir "$VERIFICATION/events"

# Aggregate Root
create_file "$VERIFICATION/Verification.cs"

# Child Entities
create_file "$VERIFICATION/entities/EmailVerification.cs"
create_file "$VERIFICATION/entities/PhoneVerification.cs"
create_file "$VERIFICATION/entities/WhatsAppVerification.cs"

# Events
create_file "$VERIFICATION/events/UserEmailVerified.cs"
create_file "$VERIFICATION/events/UserPhoneVerified.cs"

# =========================================================
# SHARED VALUE OBJECTS
# =========================================================

create_file "$IDENTITY/value-objects/UserId.cs"
create_file "$IDENTITY/value-objects/Email.cs"
create_file "$IDENTITY/value-objects/PhoneNumber.cs"
create_file "$IDENTITY/value-objects/Username.cs"
create_file "$IDENTITY/value-objects/Password.cs"
create_file "$IDENTITY/value-objects/OtpCode.cs"
create_file "$IDENTITY/value-objects/BiometricHash.cs"

# =========================================================
# STRATEGIES
# =========================================================

create_file "$IDENTITY/strategies/PasswordAuthStrategy.cs"
create_file "$IDENTITY/strategies/SocialAuthStrategy.cs"
create_file "$IDENTITY/strategies/BiometricAuthStrategy.cs"
create_file "$IDENTITY/strategies/AuthenticatorAuthStrategy.cs"
create_file "$IDENTITY/strategies/ExternalSystemAuthStrategy.cs"

# =========================================================
# REPOSITORIES
# =========================================================

create_file "$DOMAIN/repositories/IUserRepository.cs"
create_file "$DOMAIN/repositories/ICredentialRepository.cs"
create_file "$DOMAIN/repositories/ISessionRepository.cs"
create_file "$DOMAIN/repositories/IVerificationRepository.cs"

# =========================================================
# SERVICES
# =========================================================

create_file "$DOMAIN/services/UserPolicyService.cs"
create_file "$DOMAIN/services/CredentialValidationService.cs"
create_file "$DOMAIN/services/MfaPolicyService.cs"
create_file "$DOMAIN/services/AuthenticationPolicyService.cs"
create_file "$DOMAIN/services/RegistrationPolicyService.cs"




# =========================================================
# ---------------------------------------------------------
# ACCESS MODULE
# ---------------------------------------------------------
# =========================================================

echo -e "\n${YELLOW}[ACCESS MODULE]${NC}\n"

ACCESS="$DOMAIN/modules/access"

create_dir "$ACCESS"

# Module Shared Components
create_dir "$ACCESS/value-objects"
create_dir "$ACCESS/specifications"
create_dir "$ACCESS/strategies"

# Aggregate Container
create_dir "$ACCESS/aggregates"

# =========================================================
# ROLE AGGREGATE (RBAC)
# =========================================================

ROLE="$ACCESS/aggregates/role"

create_dir "$ROLE"
create_dir "$ROLE/entities"
create_dir "$ROLE/events"

# Aggregate Root
create_file "$ROLE/Role.cs"

# Child Entities
create_file "$ROLE/entities/RolePermission.cs"
create_file "$ROLE/entities/RoleAssignment.cs"

# Events
create_file "$ROLE/events/RoleCreated.cs"
create_file "$ROLE/events/RoleUpdated.cs"
create_file "$ROLE/events/RoleDeleted.cs"
create_file "$ROLE/events/RoleAssignedToUser.cs"
create_file "$ROLE/events/RoleRemovedFromUser.cs"
create_file "$ROLE/events/PermissionAddedToRole.cs"
create_file "$ROLE/events/PermissionRemovedFromRole.cs"

# =========================================================
# POLICY AGGREGATE (ABAC)
# =========================================================

POLICY="$ACCESS/aggregates/policy"

create_dir "$POLICY"
create_dir "$POLICY/entities"
create_dir "$POLICY/events"

# Aggregate Root
create_file "$POLICY/Policy.cs"

# Child Entities
create_file "$POLICY/entities/AttributeRule.cs"
create_file "$POLICY/entities/ResourceRule.cs"
create_file "$POLICY/entities/Condition.cs"

# Events
create_file "$POLICY/events/PolicyCreated.cs"
create_file "$POLICY/events/PolicyUpdated.cs"
create_file "$POLICY/events/PolicyDeleted.cs"
create_file "$POLICY/events/PolicyActivated.cs"
create_file "$POLICY/events/PolicyDeactivated.cs"
create_file "$POLICY/events/PolicyEvaluated.cs"

# =========================================================
# TEAM AGGREGATE
# =========================================================

TEAM="$ACCESS/aggregates/team"

create_dir "$TEAM"
create_dir "$TEAM/entities"
create_dir "$TEAM/events"

# Aggregate Root
create_file "$TEAM/Team.cs"

# Child Entities
create_file "$TEAM/entities/TeamMember.cs"
create_file "$TEAM/entities/TeamRoleAssignment.cs"

# Events
create_file "$TEAM/events/TeamCreated.cs"
create_file "$TEAM/events/TeamUpdated.cs"
create_file "$TEAM/events/UserAddedToTeam.cs"
create_file "$TEAM/events/UserRemovedFromTeam.cs"
create_file "$TEAM/events/TeamDeleted.cs"

# =========================================================
# ACCESS REQUEST AGGREGATE 
# =========================================================

ACCESS_REQUEST="$ACCESS/aggregates/access-request"

create_dir "$ACCESS_REQUEST"
create_dir "$ACCESS_REQUEST/entities"
create_dir "$ACCESS_REQUEST/events"

# Aggregate Root
create_file "$ACCESS_REQUEST/AccessRequest.cs"

# Child Entities
create_file "$ACCESS_REQUEST/entities/ApprovalStep.cs"

# Events
create_file "$ACCESS_REQUEST/events/AccessRequested.cs"
create_file "$ACCESS_REQUEST/events/AccessApproved.cs"
create_file "$ACCESS_REQUEST/events/AccessRejected.cs"

# =========================================================
# SHARED VALUE OBJECTS
# =========================================================

create_file "$ACCESS/value-objects/RoleId.cs"
create_file "$ACCESS/value-objects/PolicyId.cs"
create_file "$ACCESS/value-objects/Permission.cs"
create_file "$ACCESS/value-objects/Resource.cs"
create_file "$ACCESS/value-objects/AttributeKey.cs"
create_file "$ACCESS/value-objects/AttributeValue.cs"
create_file "$ACCESS/value-objects/AccessDecision.cs"

# =========================================================
# SPECIFICATIONS
# =========================================================

create_file "$ACCESS/specifications/HasPermissionSpecification.cs"
create_file "$ACCESS/specifications/HasRoleSpecification.cs"
create_file "$ACCESS/specifications/MatchesAttributeSpecification.cs"
create_file "$ACCESS/specifications/ResourceAccessSpecification.cs"

# =========================================================
# STRATEGIES
# =========================================================

create_file "$ACCESS/strategies/RoleAssignmentStrategy.cs"
create_file "$ACCESS/strategies/PolicyValidationStrategy.cs"
create_file "$ACCESS/strategies/AccessEvaluationStrategy.cs"

# =========================================================
# REPOSITORIES
# =========================================================

create_file "$DOMAIN/repositories/IRoleRepository.cs"
create_file "$DOMAIN/repositories/IPolicyRepository.cs"
create_file "$DOMAIN/repositories/ITeamRepository.cs"
create_file "$DOMAIN/repositories/IAccessRequestRepository.cs"

# =========================================================
# SERVICES
# =========================================================

create_file "$DOMAIN/services/RbacService.cs"
create_file "$DOMAIN/services/AbacService.cs"
create_file "$DOMAIN/services/PolicyEvaluationService.cs"
create_file "$DOMAIN/services/AccessDecisionService.cs"
create_file "$DOMAIN/services/TeamAccessService.cs"
