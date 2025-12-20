from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser


class UserManager(BaseUserManager):
    """
    Custom User Manager.

    Why BaseUserManager?
    --------------------
    Django provides `BaseUserManager` to handle user creation logic
    when we create a **custom user model**.

    Since we are NOT using Django's default User model (which uses username),
    Django no longer knows:
      - how to create a user
      - how to normalize emails
      - how to create a superuser

    `BaseUserManager` gives us:
      ✔ email normalization
      ✔ a standard place to define `create_user`
      ✔ a standard place to define `create_superuser`

    This manager becomes mandatory when:
      - USERNAME_FIELD is NOT `username`
      - authentication is email-based
    """

    def create_user(self, email, name, password=None):
        """
        Create and save a regular user with email and password.

        This method is used internally by Django authentication
        and must exist when using a custom user model.
        """
        if not email:
            raise ValueError('User must have an email address')

        user = self.model(
            email=self.normalize_email(email),
            name=name,
        )
        user.set_password(password)  # hashes password securely
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None):
        """
        Create and save a superuser.

        Superusers have admin-level access and are able to:
          ✔ access Django admin
          ✔ manage all users
        """
        user = self.create_user(
            email=email,
            name=name,
            password=password,
        )
        user.is_admin = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    """
    Custom User Model.

    Why AbstractBaseUser?
    ---------------------
    Django's default User model is **username-based**.
    When we want:
      ✔ email-based authentication
      ✔ full control over user fields
      ✔ no unused fields like `first_name`, `last_name`

    we extend `AbstractBaseUser`.

    `AbstractBaseUser` provides:
      ✔ password hashing
      ✔ last_login field
      ✔ authentication compatibility

    It DOES NOT provide:
      ✖ username
      ✖ permissions
      ✖ staff/admin flags

    That is why we manually define:
      - USERNAME_FIELD
      - is_staff
      - has_perm
      - has_module_perms
    """

    email = models.EmailField(
        verbose_name='Email',
        max_length=255,
        unique=True,
    )
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        """
        Check if user has a specific permission.
        Simplest implementation: admin users have all permissions.
        """
        return self.is_admin

    def has_module_perms(self, app_label):
        """
        Check if user has permissions to view the app.
        """
        return True

    @property
    def is_staff(self):
        """
        Required by Django admin.
        Only admin users are treated as staff.
        """
        return self.is_admin
