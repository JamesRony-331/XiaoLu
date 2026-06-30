package com.working.demo.entity.dto.user;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import lombok.Data;

@Data
public class UserRegisterDTO {

    @NotBlank(message = "姓名不能为空")
    @Size(max = 30, message = "姓名不能超过30个字符")
    private String name;

    @NotBlank(message = "手机号不能为空")
    @Pattern(regexp = "^1[3-9]\\d{9}$", message = "手机号格式不正确")
    private String phone;

    @NotBlank(message = "社区不能为空")
    @Size(max = 50, message = "社区不能超过50个字符")
    private String community;

    @NotBlank(message = "房号不能为空")
    @Size(max = 50, message = "房号不能超过50个字符")
    private String room;

    @NotBlank(message = "密码不能为空")
    @Size(min = 6, max = 20, message = "密码长度必须为6到20位")
    private String password;

    private String confirmPassword;
}
